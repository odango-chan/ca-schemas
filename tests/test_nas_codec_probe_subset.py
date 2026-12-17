"""Regression gates for the nas-codec 0xC9 probe subset builder.

The builder must retain the complete ``FileDescriptorProto.dependency`` closure
of every selected file. The round-2 probe failed because the subset kept
``nas_common_ies.proto`` while deleting its import
``nas_5gmm_common.proto``. These tests cover the dependency closure directly and
exercise the committed schema end to end, including a real protobuf descriptor
registry build.
"""

from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

from google.protobuf import descriptor_pb2, descriptor_pool

ROOT = Path(__file__).resolve().parents[1]
BUILDER_PATH = ROOT / "scripts/build_nas_codec_probe_subset.py"
DESCRIPTOR = ROOT / "packages/ca/protocol/nas/v1/evidence/nas_schema.descriptor.pb"


def load_builder():
    """Load scripts/build_nas_codec_probe_subset.py without making scripts a package."""
    spec = importlib.util.spec_from_file_location("build_nas_codec_probe_subset", BUILDER_PATH)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BUILDER = load_builder()


def make_file(
    name: str,
    dependencies: tuple[str, ...] = (),
    *,
    public_dependency: tuple[int, ...] = (),
    weak_dependency: tuple[int, ...] = (),
    message_name: str | None = None,
) -> descriptor_pb2.FileDescriptorProto:
    file_proto = descriptor_pb2.FileDescriptorProto(name=name)
    file_proto.dependency.extend(dependencies)
    file_proto.public_dependency.extend(public_dependency)
    file_proto.weak_dependency.extend(weak_dependency)
    if message_name is not None:
        file_proto.package = "probe.test"
        message = file_proto.message_type.add()
        message.name = message_name
    return file_proto


def parse_descriptor_set(data: bytes) -> descriptor_pb2.FileDescriptorSet:
    descriptor_set = descriptor_pb2.FileDescriptorSet()
    descriptor_set.ParseFromString(data)
    return descriptor_set


class DependencyClosureTests(unittest.TestCase):
    def names(self, files, roots):
        return [file_proto.name for file_proto in BUILDER.dependency_closure(files, roots)]

    def test_single_level_dependency_is_retained(self):
        files = [
            make_file("dependent.proto", ("dependency.proto",)),
            make_file("dependency.proto"),
        ]
        self.assertEqual(
            self.names(files, ["dependent.proto"]),
            ["dependency.proto", "dependent.proto"],
        )

    def test_multi_level_transitive_dependency_is_retained(self):
        files = [
            make_file("a.proto", ("b.proto",)),
            make_file("b.proto", ("c.proto",)),
            make_file("c.proto"),
        ]
        ordered = BUILDER.dependency_closure(files, ["a.proto"])
        self.assertEqual([item.name for item in ordered], ["c.proto", "b.proto", "a.proto"])

    def test_dependency_only_proto_without_messages_is_not_dropped(self):
        files = [
            make_file("consumer.proto", ("common.proto",), message_name="Consumer"),
            make_file("common.proto"),
        ]
        ordered = BUILDER.dependency_closure(files, ["consumer.proto"])
        self.assertEqual([item.name for item in ordered], ["common.proto", "consumer.proto"])
        self.assertEqual(len(ordered[0].message_type), 0)

    def test_public_dependency_is_retained_and_indexed(self):
        files = [
            make_file(
                "a.proto",
                ("b.proto", "c.proto"),
                public_dependency=(0,),
            ),
            make_file("b.proto"),
            make_file("c.proto"),
        ]
        ordered = BUILDER.dependency_closure(files, ["a.proto"])
        emitted = {item.name: item for item in ordered}
        self.assertEqual([item.name for item in ordered], ["b.proto", "c.proto", "a.proto"])
        self.assertEqual(list(emitted["a.proto"].public_dependency), [0])
        self.assertEqual(emitted["a.proto"].dependency[0], "b.proto")

    def test_weak_dependency_is_retained_and_indexed(self):
        files = [
            make_file(
                "a.proto",
                ("b.proto", "c.proto"),
                weak_dependency=(1,),
            ),
            make_file("b.proto"),
            make_file("c.proto"),
        ]
        ordered = BUILDER.dependency_closure(files, ["a.proto"])
        emitted = {item.name: item for item in ordered}
        self.assertEqual([item.name for item in ordered], ["b.proto", "c.proto", "a.proto"])
        self.assertEqual(list(emitted["a.proto"].weak_dependency), [1])
        self.assertEqual(emitted["a.proto"].dependency[1], "c.proto")

    def test_missing_dependency_is_an_explicit_error(self):
        files = [make_file("a.proto", ("missing.proto",))]
        with self.assertRaises(BUILDER.SubsetBuildError) as raised:
            BUILDER.dependency_closure(files, ["a.proto"])
        message = str(raised.exception)
        self.assertIn("missing dependency", message)
        self.assertIn("missing.proto", message)
        self.assertIn("a.proto", message)

    def test_dependency_cycle_is_reported_without_infinite_recursion(self):
        files = [
            make_file("a.proto", ("b.proto",)),
            make_file("b.proto", ("a.proto",)),
        ]
        with self.assertRaises(BUILDER.SubsetBuildError) as raised:
            BUILDER.dependency_closure(files, ["a.proto"])
        message = str(raised.exception)
        self.assertIn("dependency cycle", message)
        self.assertIn("a.proto -> b.proto -> a.proto", message)

    def test_out_of_range_dependency_index_is_rejected(self):
        files = [make_file("a.proto", ("b.proto",), public_dependency=(1,)), make_file("b.proto")]
        with self.assertRaises(BUILDER.SubsetBuildError) as raised:
            BUILDER.dependency_closure(files, ["a.proto"])
        self.assertIn("public_dependency index 1", str(raised.exception))
        files = [make_file("a.proto", ("b.proto",), weak_dependency=(-1,)), make_file("b.proto")]
        with self.assertRaises(BUILDER.SubsetBuildError) as raised:
            BUILDER.dependency_closure(files, ["a.proto"])
        self.assertIn("weak_dependency index -1", str(raised.exception))

    def test_duplicate_dependency_is_emitted_once(self):
        files = [
            make_file("a.proto", ("b.proto", "b.proto")),
            make_file("b.proto"),
        ]
        ordered = BUILDER.dependency_closure(files, ["a.proto", "a.proto"])
        self.assertEqual([item.name for item in ordered], ["b.proto", "a.proto"])
        self.assertEqual(len({item.name for item in ordered}), len(ordered))


class CommittedSubsetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.unfiltered_bytes, cls.unfiltered_info = BUILDER.build(False)
        cls.filtered_bytes, cls.filtered_info = BUILDER.build(True)
        cls.unfiltered = parse_descriptor_set(cls.unfiltered_bytes)
        cls.filtered = parse_descriptor_set(cls.filtered_bytes)

    def assert_dependencies_precede_dependents(self, descriptor_set):
        positions = {file_proto.name: index for index, file_proto in enumerate(descriptor_set.file)}
        for file_proto in descriptor_set.file:
            for dependency in file_proto.dependency:
                self.assertIn(dependency, positions, f"{file_proto.name} imports {dependency}")
                self.assertLess(positions[dependency], positions[file_proto.name])

    def test_standard_subsets_keep_108_and_100_rules(self):
        self.assertEqual(self.unfiltered_info["rules_reachable_from_0xc9"], 108)
        self.assertEqual(self.unfiltered_info["rules_kept"], 108)
        self.assertEqual(self.unfiltered_info["rules_dropped"], [])
        self.assertEqual(self.filtered_info["rules_kept"], 100)
        expected_dropped = {
            "R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT",
            "R-EPCO-CONTAINER-LENGTH-WIDTH",
            "R-EPCO-PROTOCOL-OPTION-LENGTH-WIDTH",
            "R-MAPPED-EPS-LEGACY-IEI-7F",
            "R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT",
            "R-QOSRULE-TRAILER-OCTETS",
            "R-SERVICE-LEVEL-AA-PARAMETER-LENGTH-WIDTH",
            "R-SERVICE-LEVEL-AA-PAYLOAD-PAIRING",
        }
        self.assertEqual(set(self.filtered_info["rules_dropped"]), expected_dropped)
        reasons = {
            item["id"]: item for item in self.filtered_info["rules_dropped_reasons"]
        }
        self.assertEqual(set(reasons), expected_dropped)
        for item in reasons.values():
            self.assertTrue(item["reasons"], item["id"])
        self.assertIn("NAS_RULE_READINESS_INCOMPLETE", reasons["R-NON-3GPP-DELAY-BUDGET-ENTRY-LAYOUT"]["readiness"])
        self.assertFalse(
            reasons["R-DELEGATED-UNKNOWN-PACKET-FILTER-COMPONENT"]["delegated_boundary_known"]
        )
        self.assertIn(
            "NAS_RULE_KIND_LENGTH_WIDTH", reasons["R-EPCO-CONTAINER-LENGTH-WIDTH"]["kind"]
        )

    def test_rule_registry_in_emitted_descriptor_matches_counts(self):
        for descriptor_set, expected in (
            (self.unfiltered, 108),
            (self.filtered, 100),
        ):
            rules_file = next(
                file_proto for file_proto in descriptor_set.file
                if file_proto.name == "nas_rules.proto"
            )
            meta = rules_file.options.Extensions[BUILDER.options.nas_file]
            self.assertEqual(len(meta.rules), expected)

    def test_target_messages_and_dependency_only_protos_are_counted_separately(self):
        for descriptor_set, info in (
            (self.unfiltered, self.unfiltered_info),
            (self.filtered, self.filtered_info),
        ):
            self.assertEqual(info["target_messages"], 83)
            self.assertEqual(info["reachable_messages_from_0xc9"], 81)
            # The Phase 2-B contract adds NasEnvelopeMetadata and
            # NasEnvelopeSelectorTerm to the support schema, so the
            # requirement/package support-message count increases by two.
            self.assertEqual(info["support_type_messages"], 55)
            self.assertEqual(info["dependency_only_proto_files"], ["nas_5gmm_common.proto"])
            self.assertEqual(info["dependency_only_proto_count"], 1)
            self.assertEqual(info["dependency_only_proto_messages"], 0)
            self.assertEqual(info["messages_retained"], 138)
            self.assertEqual(info["descriptor_file_count"], 8)
            self.assertEqual(len(descriptor_set.file), 8)
            self.assertIn("nas_5gmm_common.proto", [item.name for item in descriptor_set.file])
            self.assert_dependencies_precede_dependents(descriptor_set)

    def test_nas_common_ies_keeps_nas_5gmm_common_and_builds_descriptor_registry(self):
        for descriptor_set, expected_rules in (
            (self.unfiltered, 108),
            (self.filtered, 100),
        ):
            names = [file_proto.name for file_proto in descriptor_set.file]
            self.assertIn("nas_common_ies.proto", names)
            self.assertIn("nas_5gmm_common.proto", names)
            self.assertNotIn("nas_5gmm.proto", names)
            self.assertNotIn("nas_5gmm_ies.proto", names)
            common_ies = descriptor_set.file[names.index("nas_common_ies.proto")]
            self.assertIn("nas_5gmm_common.proto", common_ies.dependency)

            # Build the same kind of descriptor registry the codec uses. This
            # fails with "could not resolve import" when the closure is broken.
            pool = descriptor_pool.DescriptorPool()
            for file_proto in descriptor_set.file:
                pool.AddSerializedFile(file_proto.SerializeToString())
            pool.FindFileByName("nas_5gmm_common.proto")
            message = pool.FindMessageTypeByName(
                "ca.protocol.nas.v1.PduSessionModificationRequest"
            )
            self.assertEqual(
                message.full_name, "ca.protocol.nas.v1.PduSessionModificationRequest"
            )
            rules_file = next(
                file_proto for file_proto in descriptor_set.file
                if file_proto.name == "nas_rules.proto"
            )
            meta = rules_file.options.Extensions[BUILDER.options.nas_file]
            self.assertEqual(len(meta.rules), expected_rules)

    def test_repeated_generation_is_byte_identical(self):
        again_unfiltered, unfiltered_info = BUILDER.build(False)
        self.assertEqual(again_unfiltered, self.unfiltered_bytes)
        self.assertEqual(unfiltered_info, self.unfiltered_info)
        again_filtered, filtered_info = BUILDER.build(True)
        self.assertEqual(again_filtered, self.filtered_bytes)
        self.assertEqual(filtered_info, self.filtered_info)


if __name__ == "__main__":
    unittest.main()

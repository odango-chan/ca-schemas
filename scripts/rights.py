"""Rights clearance rules shared by the registry validator and the release builder.

The manifest schema allows ``publication.rights_status`` to be ``approved``,
``review-required``, ``blocked`` or ``not-applicable``. Both gates historically required the
literal string ``approved``, which made ``not-applicable`` - the schema's value for content with
no third-party rights position - unable to pass. See ``docs/sign-off-dossiers.md`` item 4.

What this module does and does not establish
--------------------------------------------
``not-applicable`` is accepted only when the package declares a ``ca-authored`` rights class in
both ``manifest.source.status`` and ``lock.source.kind``, and the lock is bound to this package
(same ``package.id`` and ``version``).

That is a **provenance declaration check, not a proof**. Both fields are hand-written YAML in
this repository, edited by the same author in the same commit; neither is derived from the
content, hashed, or signed. Binding the lock to the manifest closes the cheapest way to satisfy
the check (copying an unrelated package's lock), but an author who writes ``ca-authored`` in both
places will still pass. The gate can enforce consistency of a declaration; it cannot certify that
the declaration is true. That judgement stays with the owner decision recorded in the dossier.
"""

from __future__ import annotations

from typing import Any

# The only rights class that can carry a "no rights position to review" claim.
CA_AUTHORED = "ca-authored"


def _mapping(value: Any) -> dict[str, Any]:
    """Return ``value`` if it is a mapping, else an empty mapping, so bad input refuses cleanly."""
    return value if isinstance(value, dict) else {}


def rights_clearance(manifest: Any, lock: Any) -> tuple[bool, str]:
    """Return ``(allowed, reason)`` for releasing this package."""
    manifest = _mapping(manifest)
    publication = _mapping(manifest.get("publication"))
    status = publication.get("rights_status")

    if status == "approved":
        return True, "rights_status is approved"

    if status != "not-applicable":
        return False, (
            "rights_status is "
            + repr(status)
            + "; release requires 'approved', or 'not-applicable' for a declared ca-authored package"
        )

    manifest_class = _mapping(manifest.get("source")).get("status")
    if manifest_class != CA_AUTHORED:
        return False, (
            "rights_status is 'not-applicable' but the manifest source class is "
            + repr(manifest_class)
            + ", not 'ca-authored'"
        )

    if not isinstance(lock, dict) or not lock:
        return False, (
            "rights_status is 'not-applicable' and the manifest says 'ca-authored', but no "
            "usable source lock was available to corroborate it"
        )

    # The lock must belong to this package. Without this a lock copied from any other
    # ca-authored package would satisfy the corroboration.
    package = _mapping(manifest.get("package"))
    lock_package = _mapping(lock.get("package"))
    if not lock_package.get("id") or lock_package.get("id") != package.get("id"):
        return False, (
            "source lock belongs to "
            + repr(lock_package.get("id"))
            + ", not to "
            + repr(package.get("id"))
            + "; a lock from another package cannot corroborate this one"
        )
    if lock_package.get("version") != package.get("version"):
        return False, (
            "source lock records version "
            + repr(lock_package.get("version"))
            + " but the manifest is "
            + repr(package.get("version"))
        )

    lock_kind = _mapping(lock.get("source")).get("kind")
    if lock_kind != CA_AUTHORED:
        return False, (
            "rights_status is 'not-applicable' but the source lock records kind "
            + repr(lock_kind)
            + ", not 'ca-authored'"
        )

    return True, (
        "rights_status is not-applicable; the manifest and the package's own lock both declare "
        "ca-authored (a declaration check, not a proof of rights)"
    )

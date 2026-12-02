"""Rights clearance rules shared by the registry validator and the release builder.

The manifest schema allows ``publication.rights_status`` to be ``approved``,
``review-required``, ``blocked`` or ``not-applicable``. Both gates historically required the
literal string ``approved``, which made ``not-applicable`` - the honest value for content with
no third-party rights position - structurally unable to pass. See
``docs/sign-off-dossiers.md`` item 4 for the decision this implements.

``not-applicable`` is accepted only when the package really has no third-party rights class,
read from the two places that record it: ``manifest.source.status`` and ``lock.source.kind``.
Reading both matters because they can disagree: ``ca.shared.artifact-slots`` declares
``provenance-recorded`` in its manifest while its lock says ``ca-authored``.
"""

from __future__ import annotations

from typing import Any

# The only rights class that can carry a "no rights position to review" claim.
CA_AUTHORED = "ca-authored"


def rights_clearance(manifest: dict[str, Any], lock: dict[str, Any] | None) -> tuple[bool, str]:
    """Return ``(allowed, reason)`` for releasing this package.

    ``allowed`` is True only for an explicit ``approved`` status, or for ``not-applicable``
    backed by a ``ca-authored`` class in **both** the manifest and the lock.
    """
    publication = manifest.get("publication") or {}
    status = publication.get("rights_status")

    if status == "approved":
        return True, "rights_status is approved"

    if status != "not-applicable":
        return False, (
            "rights_status is "
            + repr(status)
            + "; release requires 'approved', or 'not-applicable' for a purely CA-authored package"
        )

    manifest_class = str((manifest.get("source") or {}).get("status") or "")
    if manifest_class != CA_AUTHORED:
        return False, (
            "rights_status is 'not-applicable' but the manifest source class is "
            + repr(manifest_class)
            + ", not 'ca-authored'"
        )

    # A missing lock is a refusal, not a pass: the lock is the second witness.
    if not lock:
        return False, (
            "rights_status is 'not-applicable' and the manifest says 'ca-authored', but no "
            "source lock was available to corroborate it"
        )
    lock_kind = str((lock.get("source") or {}).get("kind") or "")
    if lock_kind != CA_AUTHORED:
        return False, (
            "rights_status is 'not-applicable' but the source lock records kind "
            + repr(lock_kind)
            + ", not 'ca-authored'"
        )

    return True, "rights_status is not-applicable and both the manifest and the lock say ca-authored"

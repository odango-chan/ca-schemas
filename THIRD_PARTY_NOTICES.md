# Third-Party Notices

## 3GPP R19 SM Lifecycle candidates

The public PR branch currently contains two distinct source trees:

- `packages/3gpp/5gc/r19/sm-lifecycle/standard/` — the pinned original four-file source snapshot, without a CA overlay.
- `packages/ca/3gpp/5gc/r19/sm-lifecycle/standard/` — the separately identified CA-derived source snapshot, with the recorded RATTYPE-001 CommonData overlay.

The source OpenAPI files are derived from files in the Open5GS repository at commit:

`open5gs/open5gs@0c6be246f061613982519f19c07f4146d4eb3044`

The files' own descriptions contain copyright notices for the 3GPP Organizational Partners and state that all rights are reserved. The files also identify the corresponding 3GPP TS documents and versions. The Open5GS mirror is a provenance reference, not the 3GPP rights holder or a redistribution grant.

**Important:** this repository is public. The source YAML files in both trees are therefore already publicly readable and clonable from the PR branch and its Git history. The current manifests keep both downloadable Releases disabled while the redistribution basis is reviewed. A disabled Release does not make committed files private.

This notice records provenance only. It is not a redistribution license or permission. No redistribution permission is asserted here. Do not enable a Release or describe these files as approved for public redistribution until the applicable permission and required notices are documented.

See:
- `packages/3gpp/5gc/r19/sm-lifecycle/source.lock.yaml`
- `packages/ca/3gpp/5gc/r19/sm-lifecycle/source.lock.yaml`

## OpenAMSM MAS Owner 1.6.0 candidate

The public PR branch also contains the MAS Owner contract payload under `packages/openamsm/mas/v1_6_0/`. Its recorded source is the Owner publication from `odango-chan/env-openamsm@989e064cc02d4851d1e334a226bbcfd37524d5a3`, distinct from the OpenAMSM product version 2.8.0.

The source repository is private, but the copied files in this public repository are publicly readable and clonable. This notice records provenance only; it does not assert that the Owner has authorized public redistribution. Keep the package Release disabled until the Owner's distribution permission and required notices are explicitly recorded.

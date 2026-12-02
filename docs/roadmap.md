# Registry Roadmap

## Registry foundation
- [x] Establish the public repository and default branch.
- [x] Establish Registry Manifest, catalog, validation, portal, and Actions foundation.
- [ ] Merge the consumer-contract alignment changes.
- [ ] Enable GitHub Pages with Actions.

## Consumer artifact contracts
- [x] Define OpenAPI Source Bundle v1 with a strict Source Lock schema and deterministic archive layout.
- [x] Separate Source Bundle from Compiler Schema-only Interface Package.
- [ ] Publish the Compiler 3.0.0 / API `/2` Interface Package schema and Golden from the Compiler Owner.
- [ ] Implement the Schema-only Interface Package publisher only against that formal contract.

## First R19 Source Bundle
- [ ] Keep source and overlay candidates in a controlled channel. Record the RATTYPE-001 overlay separately from the original.
- [x] Run exact-head Git blob, byte-length, selected-root static closure, RATTYPE-001 shape, YAML syntax, and OpenAPI root/version checks in Registry CI.
- [ ] Complete the separate OpenAPI selected-root dialect qualification; syntax/root checks are **not** OAS3 dialect Link/Validate.
- [ ] Record per-profile validation evidence before setting the original and derived source bundles to `validation.status: passed`.
- [ ] Resolve the public redistribution basis before enabling the GitHub Release.
- [ ] Integrate Compiler pinned Source Bundle Link/Build/Verify.
- [ ] Integrate Skill Studio Source Bundle import, read-only explorer, Project Lock persistence, and reload acceptance.
- [ ] Qualify product/runtime behavior separately.

## Portal and ecosystem
- [ ] Add package dependencies, source roots, validation layers, and artifact-kind details to the portal.
- [ ] Add ca-docs links and consumer guidance.
- [ ] Add schema-diff and compatibility reporting.

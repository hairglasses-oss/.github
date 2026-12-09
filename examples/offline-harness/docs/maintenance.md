# Maintenance and release checklist

## Keep changes reproducible

- For each bug, reduce the report to a synthetic fixture. Confirm the failure before changing the implementation. Keep the regression in the suite.
- Review the supported Python versions when changing the runtime baseline. Record which versions actually ran. If a dependency becomes necessary, document its purpose, update path and integrity checks.
- Review open reports and stale instructions at each release. Identify who can review changes, publish releases and receive private security reports. Update those contacts when maintainers change.

## Before publication

- [ ] Review the full diff and release contents for unrelated files, credentials, private data and captured sessions. Use the project's private security reporting route for suspected vulnerabilities.
- [ ] Confirm rights to redistribute the contents and choose appropriate repository licensing before inviting reuse. This starter supplies no license.
- [ ] Record the candidate commit. In a clean checkout run the [README checks](../README.md#try-it), including the expected mismatch. Test malformed input and confirm it prints no input text.
- [ ] Document changes to the input schema, result format, exit codes or permission requirements. Provide a migration example for a breaking change. Identify a known-good revision and a rollback procedure.
- [ ] If the project publishes packages, build from the reviewed revision, inspect the exact artifacts and record checksums. Keep publication credentials out of the build and untrusted pull requests.

## Verify each stage separately

| Stage | Evidence to keep |
| --- | --- |
| Local checks | Candidate commit, runtime version, commands and outcomes |
| Hosted checks | Run link, actual tested commit and final result, if configured |
| Published source | Remote release or tag and the commit it resolves to |
| Published package | Registry version and digest verified against the downloaded artifact, if applicable |
| Adoption | Explicit installation or deployment check in the intended environment, if applicable |

Record unobserved stages as unknown and unused stages as inapplicable. Never count a local tag as a published release. A published package alone cannot establish adoption.

## After publication

Verify the published source or artifact from a clean directory. If a release is unsafe, announce affected versions, direct users to the last known-good version and publish a correction. Preserve the original release history. Coordinate vulnerability details privately until disclosure is appropriate.

Before retiring a version or the project, publish the support boundary, replacement or migration path and final supported revision. Update the README and reporting route before archiving.

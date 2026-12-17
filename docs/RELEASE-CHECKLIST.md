# Tagged release checklist

Before tagging a release, repeat these checks for the new version.

- [ ] Maintainer confirms authority to publish the new contributions, including employment/IP obligations where relevant.
- [ ] All selected skill instructions, examples, references and assets reviewed for personal information, confidential company facts, credentials and unauthorised third-party material; repeat after substantive changes. The automated pattern scan is not a confidentiality guarantee.
- [ ] Review retained upstream licence and copyright notices and applicable Apache-2.0 NOTICE/change obligations against the actual imported material; verify additional method and asset permissions as needed. Review restricted-source references (including the Lenny collection) for substantial reproduction; attribution is not permission.
- [ ] Choose and document the repository-wide licence for original contributions and include the appropriate notices in each standalone ZIP. Update `LICENSING.md` and each skill's `LICENSING.md` accordingly. Do not overwrite or remove existing upstream notices.
- [ ] Record historical upstream versions/commit identifiers where actually recoverable, or leave the access gap explicit. Do not fabricate exact diffs.
- [ ] Run structural validation, archive integrity tests and a secret scanner if available. Verify the build output and checksums.
- [ ] Test representative positive and negative cases in the actual supported chat and coding-agent environments. Document which hosts have not been tested.
- [ ] Update README status, changelog and this checklist; change `RELEASE_STATUS` from `review` to `approved` only after approval. Then create an explicitly approved public release. CI can attach ZIPs to a published release only when the status is approved.

Never include private review notes, employer-specific material, unreviewed personal workflows or credentials in this repository's Git history, release assets or issues. Public Git history is hard to retract.

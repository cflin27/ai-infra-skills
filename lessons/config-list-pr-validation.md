# Small configuration-list PRs

## Publication path and source identity

- Read the target repository's recent same-file PRs and current contribution rules. For a small list edit, use a supported lightweight PR workflow when it is available and appropriate. Confirm the target platform's authenticated identity first. Hand off interactive login to the user when needed.
- Search the current list and open PRs for the requested entry, and confirm the referenced public repository and applicable branch. Edit the current upstream file narrowly and read back the complete editor buffer before submitting.
- Compare the published diff with the intended change. A web editor may create a different commit from the locally tested candidate. Record both SHAs and verify the changed file's content identity before carrying local validation forward.

## Validate the changed file

- Review the paths actually exercised by CI. A passing YAML job for another directory cannot establish coverage of a changed config file. Parse the actual candidate, verify the entry is unique and in the intended group, remove the entry from a copy, and compare the remaining structure against the base. Check the text delta and whitespace separately.
- After merge, fetch the merge commit, verify its change against the first parent, and recheck parse and uniqueness on the integrated file. Record the PR head and merge SHA separately, along with actual test coverage.
- For the next similar PR, track the number of failed authentication paths, preparation-to-publication time, changed-file validation coverage, and unintended diff lines. Keep reviewer wait separate from agent execution time.

## Public evidence

[opensourceway/om-data #258](https://gitee.com/opensourceway/om-data/pulls/258) adds one repository to a YAML allowlist through a lightweight PR. Its [file diff](https://gitee.com/opensourceway/om-data/pulls/258/files) contains one added line, while the bot's validation report lists a different directory. The [merged commit](https://gitee.com/opensourceway/om-data/commit/7b311a77646e39ad5fb738ae1676ca1a8f30cfdf) has the same one-line change against its first parent. This supports the direct file-validation and source-identity checks above.

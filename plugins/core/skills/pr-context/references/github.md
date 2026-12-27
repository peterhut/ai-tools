# Pull requests on GitHub

Use the authenticated tool the host provides. The commands below use the GitHub CLI and are examples. Pass the repository explicitly.

## Read

Start with the facts that carry no opinion about the change:

```sh
gh pr view N -R OWNER/REPO --json number,url,state,isDraft,baseRefName,baseRefOid,headRefName,headRefOid,closingIssuesReferences
git fetch origin BASE_SHA HEAD_SHA && git diff BASE_SHA...HEAD_SHA
gh pr checks N -R OWNER/REPO
gh pr view N -R OWNER/REPO --json body --jq '[.body | scan("(?i)(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?|refs?|related to|part of):? +(?:[\\w.-]+/[\\w.-]+)?#[0-9]+")]'
```

`closingIssuesReferences` omits `Refs #12`. The last command prints only issue references from the description, so the requirements can be found without reading the author's case.

`gh pr diff` follows the live PR, so a push between two commands can pair one revision's diff with another's SHA. Diff the recorded commits.

Without a checkout, use the [compare endpoint](https://docs.github.com/en/rest/commits/commits#compare-two-commits). Its response includes commit messages, so filter them out before the author's case is due:

```sh
gh pr view N -R OWNER/REPO --json baseRefOid,headRefOid,changedFiles
gh api repos/OWNER/REPO/compare/BASE_SHA...HEAD_SHA --jq '{count: (.files | length), files: [.files[] | {filename, previous_filename, status, changes, shown: ([(.patch // "") | split("\n")[] | select(test("^[+-]"))] | length), patch}]}'
```

It returns at most 300 files, all on the first page. Paging only adds commits. Compare `count` with `changedFiles`, and only while both `baseRefOid` and `headRefOid` are still the recorded ones. A file is cut short when `shown` is lower than `changes`. A file with no `patch` and no `changes` can be binary, a pure rename or empty. If anything is missing, use a checkout pinned to the recorded commits or another complete source. Otherwise name the files, or the number of files, that you did not review in full.

The description, reviews and discussion hold the author's case and other verdicts. Before an independent review, stop here until its observations are recorded. Then, or for any other task, add `--json title,body,commits,reviews` and the threads.

- **Checks** belong to a commit. After a push, confirm that the runs you quote are for the current `headRefOid`. A `pull_request` workflow normally tests the merge of head and base, so it can pass or fail for reasons outside the branch. An absent check, often caused by path filters, is not a pass.
- **Threads.** The REST comment endpoints do not report resolution. Use GraphQL `pullRequest.reviewThreads` with `isResolved`, `isOutdated`, `path` and `line`, and page through it. Outdated means the code moved. The point may still stand. General discussion is separate, under the issue comments endpoint.
- **Edits.** GraphQL `pullRequest.userContentEdits` shows who changed the description and when. Use it when the text differs from what you last wrote.

## Write

Create with `gh pr create --base BASE --head BRANCH --title T --body-file FILE`, as a draft when required evidence is still pending.

Updating the body replaces all of it, and GitHub offers no compare-and-swap for that. Fetch the live body to a file, edit that file, fetch again and compare immediately before sending, then read back. A small race remains.

```sh
gh api repos/OWNER/REPO/pulls/N --jq .body > live.md
gh api -X PATCH repos/OWNER/REPO/pulls/N -F body=@edited.md --jq .html_url
```

Link code and evidence by the full commit examined (`/blob/SHA/path#L10-L20`), with a short label in the text. A branch link silently changes what it shows, so keep it for pointing to maintained guidance.

`Closes #12` closes the issue on merge. Use `Refs #12` when work remains.

## Artifacts

GitHub can attach Markdown and HTML documents to a PR. This is a [public preview](https://docs.github.com/en/pull-requests/reference/pull-request-artifacts) enabled per person, so some reviewers will have no Artifacts tab. Use one only for material too large for the description, or where interaction helps answer the question, and keep the conclusion in the description.

Publish through the GitHub MCP server's `pull_request_artifacts` feature or the official [`gh-pr-artifact`](https://github.com/github/gh-pr-artifact) extension. Installing either needs the user's agreement. These are document attachments, unrelated to Actions build artifacts.

```sh
gh pr-artifact list N -R OWNER/REPO --commit all --json number,name,commitOid
gh pr-artifact publish N -R OWNER/REPO walkthrough.html --commit FULL_SHA
```

- **State the commit.** Without `--commit`, a publish is tied to the current head, even when the document describes an older one. Pass the commit you actually examined, and print it inside the document too.
- **After a push,** the default list shows only versions for the new head. Earlier ones stay available with `--commit all`. Update the document from the new revision and publish again under the same name, or leave it on its old commit. Changing only the association makes old evidence look current.
- Publishing under a name you already used adds a version. A document's type is fixed, and other people's artifacts with the same name are untouched.
- Confirm with `view` that the stored commit and content are the ones you intended.

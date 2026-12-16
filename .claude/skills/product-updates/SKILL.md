---
name: product-updates
description: Use when the user asks for product updates, AI update summaries, release notes for a new HelpDesk Helm chart version, or to "do the weekly updates" — anything that adds to product-updates.md or audits the doc pages its entries point at.
---

# Product Update Workflow

Runs whenever a new HelpDesk Helm chart version has been tagged in `duplocloud/duplo-ai-helm` (resumes from the last tag it covered — see Step 1). Two phases, each ending in its own PR:

1. **Changelog** (Steps 1–3) — one new section per chart version, added to the public-facing product updates page.
2. **Docs** (Step 4) — for each published item, check whether the product docs need creating or correcting, and do it; screenshot-bearing pages go through the Playwright skill.

Phase 2 is part of the job, not an optional extra. Announcing a feature in the changelog while leaving its doc page stale or absent is the failure mode this skill exists to prevent.

**Sections are keyed to Helm chart versions, not calendar periods.** A customer reads `helm list`, sees `0.2.23`, and must be able to find exactly what that version contains. Nothing is published for work that is not yet in a GA chart tag — it waits for the next run.

---

## Fixed Config (never ask the user for these)

### GitHub Repos & Branches
| Repo | Branch |
|------|--------|
| `duplocloud-internal/duplo-ai-helpdesk` | `main` |
| `duplocloud-internal/duplo-ui` | `master` |
| `duplocloud-internal/claude-code-generic-ai-agent` | `main` (default) |
| `duplocloud/duplo-ai-helm` | `main` (default) — the HelpDesk chart; tags and dates come from here |

**The chart repo moved on 2026-11-21** from `duplocloud-internal/helpdesk-helm` to the public `duplocloud/duplo-ai-helm`. The old repo is frozen and stops at `v0.2.25`; `v1.0.0` and later exist only in `duplocloud/duplo-ai-helm`. The new repo carries tags from `v0.2.24-hotfix.3` on, so for any older tag (or a `compare` whose base is older) use `duplocloud-internal/helpdesk-helm`. `duplocloud/helm` is a GitHub redirect to `duplocloud/duplo-ai-helm`; always use the real name. If a release the user says is out has no tag in either repo, check whether the chart has moved again (the old repo's latest commit or README names the new home) before treating it as unreleased.

---

## Step 1 — Determine the Tag Range

There is no local state to read — this skill runs from inside the tracked `docs` repo and keeps no files of its own. The range comes from **this skill's own past PRs on GitHub**, identified by a hidden marker (see Step 3b), expressed as a chart tag.

1. Find the docs repo's GitHub remote from the current directory: `gh repo view --json nameWithOwner -q .nameWithOwner` (do not hardcode an org/repo).
2. Search merged PRs on that repo for the marker, most recent first:
   ```bash
   gh pr list --repo <owner/repo> --state merged --search "product-updates-skill-marker in:body" \
     --json number,title,mergedAt,body --limit 5
   ```
3. Take the most recent result and read `covered_through_tag=vX.Y.Z` from its hidden marker. That tag is the **last version already published** — the new window starts at the tag after it.
4. If no marker is found (first run, or a run before the marker carried a tag), the watermark is the **newest `## vX.Y.Z` heading already in the file** — read it, state it, and confirm with the user. Do not infer it from `git log` or from which PR last touched the file; the heading is the fact.
5. List the GA tags that have landed since, oldest first. **"Since" means by date, not by version.** A hotfix on an older line (for example `v0.2.25-hotfix.1`, tagged the day after `v1.0.0`) sorts *below* a newer watermark with `sort -V`, so a version-only cut skips it. List every `v*` tag dated after the watermark tag's date, plus any tag between the watermark and the newest heading in the file that has no `## <tag>` heading yet, and confirm each with the user. **GA tags are `v*` only — `rc-*` tags are release candidates and are never a section.** Sort with `sort -V`: plain string order puts `v0.2.9` after `v0.2.23`.
   ```bash
   gh api repos/duplocloud/duplo-ai-helm/tags --paginate --jq '.[].name' | grep '^v' | sort -V
   ```
   For each new tag, record its date — this is the section's date and the `until` bound for its commits:
   ```bash
   gh api repos/duplocloud/duplo-ai-helm/commits/<tag> --jq '.commit.committer.date[:10]'
   ```
6. **No new GA tag since the marker → stop.** Tell the user there is nothing to publish yet and which RC (if any) is in flight. Do not publish an "Unreleased" or "Upcoming" section, and do not fall back to a date range.

Before fetching any commits, state the tags you will cover (with dates) and the marker PR you resumed from, and confirm with the user.

### One section per tag — unless the tag shipped nothing

Each new GA tag normally gets its own `## vX.Y.Z — Month D, YYYY` section. The exception is a tag whose diff from the previous tag carries no app image bump:

```bash
gh api repos/duplocloud/duplo-ai-helm/compare/<prev-tag>...<tag> \
  --jq '.commits[].commit.message' | head -20
```

- Only `Bump version`, `.helmignore`, packaging, size-guard, `Chart.yaml` → **skip that tag; it has no section.** Its items belong to the previous tag. (Real case: v0.2.19 only fixed chart packaging after v0.2.18 — everything is listed under v0.2.18.)
- Image bump for **one service only** (`Update DuploAgent image tag`, `bumping ui`) → that tag's section holds **only items whose `Changes in:` matches that service**. Agent image → `Agent` items; UI image → `Frontend` items; backend image → `Backend` items. (Real case: v0.2.15 bumped the UI, v0.2.16 only the agent — AWS EFS Support went under v0.2.15, Slack Message Batching under v0.2.16.)
- Image bump for several services, or a generic `bumping image versions` → normal section, takes everything merged in its window.

Say which tags you are skipping or restricting and why, as part of the confirmation above.

Hotfix tags (`v0.2.24-hotfix.1`) are GA tags and get a section like any other; `sort -V` places them after their base release and before the next one. Release names differ by system: ClickUp and commit messages say `0.2.24.1`, the chart tag is `v0.2.24-hotfix.1`. The heading uses the tag exactly as GitHub lists it.

**Security-only or bug-fix-only tags get a one-line section, not numbered items.** When a tag (typically a hotfix) shipped only CVE patches or only bug fixes, still give it its `## vX.Y.Z — Month D, YYYY` heading, and under it write a single paragraph between `---` rules saying what kind of release it is and naming the customer-relevant fixes. Do not skip the tag, since customers look up the version they run. Real cases: v0.2.24-hotfix.2 (Brotli CVE patch only) and v0.2.24-hotfix.3 (SSO proxy redirect URLs, MongoDB CVE patch, `script` restored).

### Step 1b — Ask for the release's ClickUp list and release-notes doc

For each tag being covered, **ask the user whether a ClickUp release list or release-notes doc exists for it, and for the links.** Releases live in the AI Product space, `Releases` folder, one list per release (named like `0.2.24.1`). Do not skip the question because the commits look sufficient: commit and merge dates cannot tell you what was in the release cut, and that gap has already put six unreleased items into a published section.

URL shapes: a list is `.../v/li/<list_id>`, a doc is `.../v/dc/<document_id>`.

- **The release-notes doc** (`clickup_list_document_pages`, then `clickup_get_document_pages` with `text/md`) is **the primary source when it exists.** It is written at release time by the people who verified the release, so it states what actually shipped. Build the draft from its items; do not re-derive inclusion from commits.
- **The release list** (`clickup_get_list`, `clickup_filter_tasks` with `include_closed`) is a release-process checklist (sync, build, regression, release), not a list of features. Use it to confirm the release exists, its exact name, and that its tasks are `released`. Do not expect feature content in it. If a list does hold feature tickets, treat them as candidates and check them against the doc.
- **Check the doc's size against the release before trusting it.** For a release cut from a fresh `release/X` branch, as opposed to a hotfix, the doc may describe only the work done during the cut (fixes from the release list) and leave out everything that came in from `main`. That's what happened with 1.0.0: the doc had 6 enhancements and 37 tickets, while `release/1.0.0` held about 320 commits not in 0.2.25, including the rebuilt Marketplace, the Agent Setup Wizard, Duplo Login and OAuth for MCP servers. Count the commits on the release branches that aren't in the previous release (`git log --no-merges pin/<prev>..pin/<this>` in each repo) and compare them with the doc. If the doc is clearly short, draft from those commits, list the extra items as "in commits, not in the release doc" for the user to approve, and leave out tickets that were cherry-picked into the previous release and already announced. Match on the feature's code, not just the ticket ID: a ticket ID in an earlier branch's history can come from a backend-only cherry-pick while the UI arrived later, and then the item belongs to the later release.
- **Neither exists** → say so and continue to Step 2 with commits as the only source. Then expect more mistakes in inclusion and mark the draft accordingly.

Using the doc:
- Skip its **Bug fixes** section. The public page has no bug section.
- Map the remaining items to `Feature` or `Enhancement`, rewrite them in the Step 3 customer-facing style, and set `Changes in:` from what each item touches.
- Items in the doc but not in the commits still go in the draft. Items in the commits but missing from the doc do **not** go in silently; list them for the user as "in commits, not in the release doc".
- Run the two-products test from Step 2 only for items whose product is unclear. The doc comes from the AI Product space, so most items are in scope.

For extra context on what customers are running, the channel pins in `duplocloud-internal/ai-release` (`release-channels/channels/*.yaml`) show which version each channel holds. A tag can be published while `stable` and `hd-stable` still point at an older one; mention that in the PR rather than treating it as a reason to withhold the section.

---

## Step 2 — Fetch Commits

**When Step 1b found a release-notes doc, commits are a cross-check, not the source:** fetch them to find items that shipped but are missing from the doc, and report those to the user. They do not decide inclusion, and the placement and whole-stack tests below only apply to items taken from commits. **With no doc, commits are the only source** and every rule below applies in full.

The commit window for a tag is **(previous tag's date, this tag's date]**. For the first new tag, the previous tag is the one in the marker. Use `since` = previous tag's date and `until` = this tag's date when fetching; a commit on the boundary day belongs to the tag whose date it matches.

Fetch all 4 repos **in parallel** (single message, four tool calls), one window per tag:
```
owner: duplocloud-internal
repo: [each repo]
sha: [branch per table above]
since: YYYY-MM-DD  (previous tag's date)
until: YYYY-MM-DD  (this tag's date)
perPage: 100
```

Use `mcp__plugin_github_github__list_commits` (NOT `mcp__github__list_commits` — that tool has auth issues).

### An item ships only when its WHOLE stack has shipped

A frontend change reaching production does not mean the feature has. Many features need a backend half, and the two repos release independently — so UI can be live for a capability the server cannot yet fulfil. **Announcing that tells the customer they can do something they cannot.**

This is not hypothetical here. `duplo-ai-helpdesk` releases only from `main` (`rc.yaml` checks out `ref: main`; `promote.yaml` promotes that RC to production; every GitHub release targets `main`). Day-to-day backend work lands on `dev`, and `dev` → `main` release merges have been rare — at the time of writing, none since 2025-08-29, leaving hundreds of backend commits unreleased. So a `duplo-ui` feature whose server side sits on `dev` is **not** available to end users, however complete the UI looks.

For every candidate item, establish that its backend dependency has actually shipped:

1. **Does it need a backend at all?** Pure presentation — layout, navigation, validation, display formatting — does not. Anything that reads or writes data, enforces a policy, or calls an endpoint does.
2. **Which backend?** See "Two products, one UI" below. Ticket prefixes (`DUPLOAI-` vs `DUPLO-`/`CUST-`) are a weak hint that has been **wrong repeatedly** — never classify on prefix alone.
3. **Has that backend shipped in this tag?** The chart's backend image is built from `main`, so for `duplo-ai-helpdesk` the test is whether the supporting code was on **`main` on or before the tag's date** — not merely on `dev`, and not on `main` today if it got there after the tag:
   ```bash
   gh api repos/duplocloud-internal/duplo-ai-helpdesk/contents/<path>?ref=main   # present on main?
   gh api "repos/duplocloud-internal/duplo-ai-helpdesk/commits?sha=main&path=<path>&until=<tag-date>T23:59:59Z"
   ```
   Comparing `main...dev` shows what is still unreleased.
4. **Not yet shipped → hold the item.** Do not publish it, and do not soften it into a vaguer entry. Say in the draft review which items were held and why, so the user can overrule if they know a release is imminent. A held item is picked up by a later run once a tag carries its backend — which is exactly what the resume-from-marker mechanism is for.

When a dependency genuinely can't be determined from the code, ask rather than assuming it shipped. The asymmetry matters: a deferred item is published a month late, a wrongly-published one tells customers a feature exists when it doesn't.

### Two products, one UI — and the field-level test

`duplo-ui` is a **shared frontend serving two separate products**:

- **AI product** — backend in `duplo-ai-helpdesk`. In scope.
- **Core platform** (the older DuploCloud platform) — backend in `duplocloud-internal/duplo`, documented under `automation-platform/` in this repo. **Out of scope** for this changelog, and its docs are not touched in Step 4.

Both products manage overlapping cloud resources (RDS, EKS node groups, EFS, SQS, EC2 hosts, ElastiCache …), and `ai-helpdesk` has its **own independent implementations** of many of them — not a passthrough to the core platform. It provisions directly via the AWS SDK (`AwsPassThroughServiceBase`, `AzurePassThroughServiceBase`, `K8sPassthroughServiceBase`) with its own MongoDB-backed resource model. So "this is an AWS resource" says nothing about which product shipped it.

**Two signals, applied in order. Neither alone is sufficient.**

**Signal 1 — which UI surface?** Check the changed file paths on the `duplo-ui` PR:
```bash
gh api repos/duplocloud-internal/duplo-ui/pulls/<PR>/files --jq '.[].filename'
```
- `portal/ai-studio/…` → AI Studio (AI product surface)
- `portal/src/…` → legacy core portal → **out of scope**
- `portal/common-lib/…` → shared; judge by what else the PR touches

**Signal 2 — the field-level test (this is the one that matters).** A resource type existing in `ai-helpdesk` does **not** mean this cycle's specific new capability exists there. Repeatedly, the resource was present while the announced field was not — the UI change was surfacing a *core-platform* field through the shared frontend.

So check for the **specific field, action, or endpoint the item announces**, not the resource type:
```bash
# does the resource exist at all?
gh api "repos/duplocloud-internal/duplo-ai-helpdesk/git/trees/main?recursive=1" --jq '.tree[].path' | grep -i <resource>
# then: does THIS capability exist in its spec/model/controller?
gh api "repos/duplocloud-internal/duplo-ai-helpdesk/contents/<SpecFile>.cs?ref=main" --jq '.content' | base64 -d | grep -i <field>
```

Worked examples from a real run — same resource, opposite answers:

| Announced item | Resource in `ai-helpdesk`? | Field present? | Verdict |
|---|---|---|---|
| RDS Performance Insights | yes | `EnablePerformanceInsights` ✅ | **in scope** |
| RDS subnet group selection | yes | `DbSubnetGroupName` ✅ | **in scope** |
| EKS node group autoscaler / custom AMI / disk encryption | yes | no such fields ❌ | core platform — **exclude** |
| SQS dead letter queue | yes | no DLQ field in spec ❌ | core platform — **exclude** |
| EFS automatic backups | yes | no backup field ❌ | core platform — **exclude** |
| EC2 host AMI create/snapshot/share | yes | no such actions ❌ | core platform — **exclude** |
| AppRunner, OpenSearch, Amazon MQ, Azure VM | no controller at all ❌ | — | core platform — **exclude** |

The pattern to internalise: **resource-type presence is necessary but not sufficient.** Always confirm the specific capability. When the field isn't there, the feature belongs to the core platform and does not go in this changelog, however prominent the UI work was.

**Filter out noise commits** — skip anything that looks like:
- Version bumps (`Bump version from X to Y`)
- Image tag updates (`Update container image tags`, `Update DuploAgent image tag`) — these decide section boundaries in Step 1, but they are never items themselves
- Merge branch commits (`Merge branch 'main' into feature/...`)
- Build/CI-only changes unless there's a meaningful feature in the message
- Fixing tests, fixing build issues (unless the underlying change is notable)

Group remaining commits by feature/PR — multi-commit PRs count as one item.

**Place each item by its LAST required commit, not its first.** A ticket branch rarely lands in one commit, and the write-up describes the finished feature — every bullet, including a sub-capability named only in passing ("including ingress groups"). Before assigning a tag:
1. Pull the full commit history for that ticket ID / feature branch / keyword across the **whole** candidate window, not just the first grep hit.
2. Check every sentence and bullet you are about to write against that list. If a bullet's capability only exists as of a later commit, the item's date is that later commit's date — not the first one found.
3. A genuine bug fix or polish commit after the described feature is already complete does not move the item (e.g. a "bug fix" PR title, or a refinement not named in the write-up's own text).

Two real misses from the June–September backfill, both caught only by re-checking every bullet against the full history: "HelpDesk Audit Trail" listed 401/403/404/405 capture, which didn't exist until three weeks after the item's first commit; "Kubernetes Ingress Support" named "ingress groups" explicitly, which shipped one day after the tag the item was first placed under. Both moved forward one tag once checked properly.

**A feature whose parts landed in different tag windows is two items, not one.** Write each half as its own entry under its own tag, with a title that stands alone (real case: "Ticket Creation Flexibility" became "Optional Scope on Ticket Creation" under v0.2.21 and "Create Tickets Without a Spec" under v0.2.23). Do not pull the earlier half forward into the later tag, and do not describe work the tag does not contain.

---

## Step 3 — Draft & Approve the Update List

### Step 3a — Present the draft for review

Before writing any file, present the full list of updates **in the exact `.md` format** (see format below) directly in the chat for the user to review. Do not write the file yet.

**Rules for the draft:**
- **No `Bug` items** — skip anything that is purely a bug fix
- Label each item as exactly one of: `` `Feature` `` or `` `Enhancement` ``
  - `Feature` = new capability that didn't exist before
  - `Enhancement` = improvement to an existing capability
- Each item: numbered, label tag, bold title, one-liner, 3 bullet points (fewer if genuinely only 2 noteworthy points), `Changes in:` line
- `Changes in:` uses backtick labels — pick from: `` `Backend` `` `` `Frontend` `` `` `Agent` `` `` `Helm` ``
- **Up to 25 items per section — a hard ceiling, with no floor.** Section size tracks how long the tag's window was: a tag a week after the last one may carry one or two items, and a tag after a six-week gap can carry twenty (v0.2.18 followed a 41-day gap). Both are normal and need no explanation. Merge minor related commits into one item.
- **If the list exceeds 25, the bar for inclusion is too low — raise it.** Do not publish an over-length section and flag it; fix it. In order:
  1. **Cut** the items that aren't really product news — small validation tweaks, field-level additions, copy and layout adjustments, consistency passes, internal refactors surfaced in the UI. If a reader wouldn't change what they do on learning it, it doesn't earn a numbered entry.
  2. **Merge** what remains into the capability it belongs to. Several changes to one feature area are one item with bullets, not three items.
  3. Only then check the count again.
- **Never pad to reach a number.** Do not split one capability across several items, and never promote excluded work (bug fixes, internal changes, reverted features, anything whose backend hasn't shipped) to make a section look fuller. A short section is a correct section when the period was quiet or most of the work was out of scope.
- When in doubt about a borderline item, leave it out — the changelog is a highlights document, not a complete record of every merge.
- **No technical implementation details** — this is a customer-facing document. Describe *what* changed and *why it matters*, not *how* it was built. No mention of internal class names, API endpoints, database fields, test counts, or code-level specifics.

### Format (copy exactly)

The heading is the chart tag and its date — not a month, not a date range, never agreed ad hoc. What must be copied exactly is the *item* format beneath it.

```markdown
## v0.2.24 — November 3, 2026

---

**1.** `Feature` — **Title Here**
One-sentence description of what changed and why it matters to the user.
- What users can now do (capability-first)
- What this replaces or improves
- Any notable scope or constraint worth knowing

Changes in: `Backend` `Frontend`

---
```

After presenting the draft, ask: **"Does this look right? Any changes before I write the file?"**

---

### Step 3b — Sync, write, and publish (after approval)

Once the user approves (or requests edits and approves the revision):

**1. Pull latest from the docs repo first** — before touching any files:
```bash
cd "/Users/amal/Documents/github/duplocloud/docs"
git fetch origin && git pull origin <current-branch>
```

**2. Insert the section(s) into the public-facing product updates doc**

**Additional rule:** Keep all bullet points at the capability/outcome level. If a bullet sounds like it belongs in a pull request description, rewrite it as a user benefit.

Heading is `## vX.Y.Z — Month D, YYYY`, where the date is the tag's commit date from Step 1. The tag is written with its `v` prefix, exactly as GitHub lists it.

Place newest first, directly after the `# Product Updates` heading.

**If a section for that tag already exists, append into it — do not create a second one.** This happens when a run was interrupted after writing part of a tag, or when held items (Step 2) are later confirmed as shipped in a tag that is already published; the later run adds to the bottom of the existing section and continues its numbering.

**When one run produces several sections, order those newest-first too.** The whole page reads newest-first, and that applies within a single insert as much as between inserts — a run covering v0.2.24 and v0.2.25 writes **v0.2.25 above v0.2.24**. This is easy to get wrong: the natural way to draft is oldest-first, and inserting that block at the top leaves the newest section buried underneath. Check the final heading order before committing.

The month-based sections below `## May 2026` are historical and are never touched — they predate the first chart tag.

**3. Commit, push, and create a PR**

Stage only `product-updates.md`:
```bash
git add product-updates.md
git commit -m "Add product updates for {vX.Y.Z, or vX.Y.Z–vX.Y.W for several}"
git push origin <current-branch>
```

**The PR body must carry the checkpoint marker** — this is what Step 1 reads on the *next* run to find where to resume, so it must be present on every PR this skill creates, with no exceptions. Write the body to a file first (avoids shell-quoting issues with the HTML comment) and pass it via `--body-file`:

```bash
cat > /tmp/pr-body.md << 'EOF'
## Summary

{list all items covered, grouped by chart version, then by label (Features / Enhancements)}

---
_Generated by the `product-updates` skill. This was the last update produced by this skill — covering HelpDesk Helm chart versions through {newest tag}. The next run resumes from the tag after it._
<!-- product-updates-skill-marker: covered_through_tag={newest tag, e.g. v0.2.24} -->
EOF

gh pr create --title "Product updates: {vX.Y.Z, or vX.Y.Z–vX.Y.W}" --body-file /tmp/pr-body.md
```

- `{newest tag}` is the **highest** GA tag this run published a section for, written with its `v` prefix. A tag skipped in Step 1 for shipping nothing (e.g. v0.2.19) still counts as covered — put the skipped tag in the marker if it is the newest, so the next run does not try to publish it again.
- The HTML comment is invisible when the PR renders on GitHub; the italic line above it is the human-visible equivalent, so anyone reading the PR (not just the skill) can see it's the checkpoint.
- Do not alter the exact key `product-updates-skill-marker:` or the field name `covered_through_tag=` — Step 1's search depends on them. The older `covered_through={date}` form is retired; if Step 1 finds only that form, treat it as "no marker" and fall back to the newest `## vX.Y.Z` heading.

Do not stop here. The changelog entry announces a feature; Step 4 makes sure the docs actually describe it.

---

## Step 4 — Audit the Product Docs for Each Update

### Pin the docs to a release (do this before reading any code)

Docs describe what customers run, which is the **latest GA helm tag** — not `main`/`master`, which are ahead of it. Every code check, "does this control exist" test and screenshot in Step 4 is pinned to that release.

1. Take the newest GA tag from Step 1 (the `v*` tag list; skip `rc-*`). For a standalone doc-refresh pass with no changelog run, take the newest `v*` tag from `gh api repos/duplocloud/duplo-ai-helm/tags`.
2. Read the image tags that chart pins: `git show <tag>:values.yaml` in `duplocloud/duplo-ai-helm` (or `helpdesk-helm` for tags before the move) (backend `quay.io/duplocloud/backend`, UI `quay.io/duplocloud/duplo-ai-ui` from 1.1.0 or `quay.io/duplocloud/duplo-ai-helpdesk-ui` before it, and the agent image).
3. Find the source for each image tag in its repo, usually a `hotfix/<image-tag>` or release branch, otherwise a git tag. Check `git branch -r` and `git tag -l`. If none matches, stop and ask the user rather than falling back to `main`/`master`.
4. Read code only from that ref (`git show <ref>:<path>`, `git grep ... <ref>`). Work merged to `main`/`master` after the cut is not shipped: don't document it, and don't treat its absence as a bug.
5. Check what the capture environment (salesdemo or any other) actually runs against the chart tag. If it runs something different, write the text from the pinned release, take screenshots from the environment, and flag the gap to the user.
6. State the pinned tag and refs at the top of the audit table, and record them in the tracker file. When a newer GA tag lands, previously finished pages don't need rework unless the user asks for it.

As of 2026-11-16 the newest GA tag is `v0.2.24-hotfix.3` (released 2026-11-05; backend and UI image `0.2.24.3`), with source branch `hotfix/0.2.24.3` in all three repos. Release branches get deleted on the remote after a release (`hotfix/0.2.24.1` was), so always keep a local `pin/<image-tag>` branch that survives a `git fetch --prune`, and record its SHA here: `duplo-ui` `4489a8b67`, `duplo-ai-helpdesk` `89b9df93f`, and `claude-code-generic-ai-agent` `1a74fe2` (the agent image; include it whenever a claim is about what the agent does at runtime). The previous pin `pin/0.2.24.1` is still kept locally.

A product update entry is an announcement, not documentation. Every item published in Step 3 may also need its own doc page created or corrected, and the changelog entry cross-linked to it (the established pattern — see the existing entries that link out, e.g. `[**HelpDesk Audit Trail**](../armor/helpdesk/audit-trail.md)`).

### Step 4a — Work out what each item needs

For every item in the section just published, determine one of three outcomes. **Verify against the actual docs and the actual product code — do not infer from the commit message alone.**

1. **No doc change** — the feature is internal plumbing, or an existing page already describes it accurately.
2. **Doc change, no screenshots** — text-only. Typical when the feature is deployment/env-var driven, backend-configured, or a wording/accuracy correction to existing prose.
3. **Doc change, screenshots needed** — there is new or changed **UI** a reader has to see: a new page, new form, new fields, a new tab, a changed workflow.

To decide, for each item:
- Search the docs repo for existing coverage: `grep -ril "<feature keywords>" --include=*.md .`
- Read the page that would own it and check whether it is actually accurate, not merely adjacent — an existing page mentioning the feature name is not the same as documenting the new behaviour.
- Where the distinction matters, check the product source for whether the feature has admin UI at all. A feature with no UI surface is category 2 even if it sounds visual. Conversely, if the UI shipped but the described control doesn't exist in the pinned release, say so rather than documenting a draft that never shipped.

Then present the full audit to the user as a table, and wait for approval before changing anything:

| # | Update | Needs doc? | Target page | Screenshots? |
|---|--------|-----------|-------------|--------------|
| 1 | Feature name | Yes — new page | `armor/<section>/<page>.md` | No |
| 2 | Feature name | Yes — correction | `armor/<existing>.md` | Yes |
| 3 | Feature name | No — internal only | — | — |

State the reasoning for every "No", and for every "Yes" say whether it's a new page or an edit to an existing one. The user may reclassify any row — a "No" can become a "Yes", and a screenshot call can go either way. Respect the reclassification rather than re-arguing it.

**When the audit spans more than a handful of pages, keep a temporary tracker file** (e.g. `/tmp/<repo>-<audit-name>-pages.md`) listing every page with a `[ ]`/`[~]`/`[x]`/`[-]` checkbox, its embed/change count, and any open question specific to that page (a hold, a stale-text flag, a security note). Update its checkbox the moment a page's commit lands — don't batch the updates for later. This is what let A1 resume cleanly across sessions; without it, "which pages are left" has to be re-derived from scratch each time.

### Step 4b — Text-only updates (no screenshots)

Handle these first — they're self-contained and don't need a browser.

Same draft-then-approve rhythm as Step 3, **per page**:
1. Show the user the proposed content for that page, and say exactly where it goes (new file at path X, or inserted into existing page Y under heading Z).
2. Get approval for that page.
3. Write it.

Batch the drafts into one message where several pages are small, but keep each page's destination explicit. Do not write any file before its draft is approved.

For each page written:
- Add the cross-link from the changelog entry in `product-updates.md` to the new/updated page, matching the existing link style.
- If a new page is added, update `SUMMARY.md` to place it in the nav under the right parent.
- If a new sub-page needs to nest under a currently-flat section, convert the section first (`git mv armor/x.md armor/x/README.md`) and fix that file's image paths for the new depth (one more `../` than before). Follow the image-path rule below, not §17 of the Playwright skill — its "one extra `../`" convention is wrong for this repo.

**Image-path depth rule (applies to every page you write or edit, text-only or screenshot).** A file N directories below the repo root reaches `.gitbook/assets/` with exactly N × `../` — `armor/x.md` → `../.gitbook/assets/`, `armor/sub/x.md` → `../../.gitbook/assets/`. Work this out from the file's own path; never copy the prefix from a sibling or existing page, because several pages here have carried an extra `../` that breaks the IDE preview (fixed in Sep 2026, but don't assume every page is clean). Before committing, check that every `.gitbook/assets/` reference in the changed pages resolves to an existing file:

```bash
python3 - <<'PY'
import os,re,subprocess
from urllib.parse import unquote
pats=[r'src="([^"]*\.gitbook/assets/[^"]+)"', r'\]\(<([^>]*\.gitbook/assets/[^>]+)>\)', r'\]\(([^)<\s]*\.gitbook/assets/[^)\s]+)\)']
for p in subprocess.run(['git','diff','--name-only','HEAD','--','*.md'],capture_output=True,text=True).stdout.split():
    s=open(p).read(); d=p.count('/')
    for pt in pats:
        for r in re.findall(pt,s):
            if r.split('.gitbook')[0].count('../')!=d: print('WRONG DEPTH',p,r)
            elif not os.path.exists(unquote(os.path.normpath(os.path.join(os.path.dirname(p),r)))): print('MISSING',p,r)
PY
```

No output means every image resolves. Fix anything it reports before committing.

### Step 4c — Updates that need screenshots

These require driving the real product in a browser. **Use the Playwright documentation skill** for each one.

That skill lives at `/Users/amal/Documents/github/duplocloud/Playwright-Documentation/.claude/skill_playwright_documentation.md`. It is a plain file, not a registered skill — read it with the `Read` tool; do not try to invoke it via the `Skill` tool.

Work through screenshot items **one feature at a time**, not in parallel — each needs a live browser session and per-screenshot review.

For each:
1. Read the Playwright skill first and follow it as written. The parts that matter most here: probe before writing the full test (§1), the interactive review loop showing each PNG for approval (§1), present the script before running anything that creates or modifies real data (§12), and the sensitivity review before publishing any screenshot of real content (§15).
2. Draft in `Playwright-Documentation/Docs/<section>/` as that skill directs, then move the approved page into this repo following its §17 checklist (file layout, `SUMMARY.md`, copying only the referenced assets) — but set image-path depth by the rule in Step 4b, not §17's convention.
3. Cross-link the changelog entry to the finished page, same as 4b.

If the live product isn't reachable, or a capture session can't be completed now, do not fake it or write the page without the screenshots. Report which items are still outstanding and leave them for a follow-up run — a text page that promises screenshots it doesn't have is worse than a deferred item.

### Step 4d — Ship the doc updates

The doc work is a **separate PR** from the changelog PR in Step 3. Keeping them apart means the changelog can merge on its own cadence while doc pages go through their own review, which is how PRs #152/#153 were handled against the #150 changelog.

Title it for the coverage, e.g. `docs: cover N {Month} product updates across {area}`. Body should list each page added or changed and what it documents.

Do **not** put the `product-updates-skill-marker` comment in this PR — the marker belongs only on the Step 3 changelog PR, which is what defines the covered-through date. A second marker would create an ambiguous checkpoint.

Stage deliberately: only the doc pages, `SUMMARY.md`, and the `.gitbook/assets/` images this change actually references. Never `git add -A` — this repo's working tree routinely carries unrelated untracked files (`.DS_Store`, editor settings, stray backups).

---

## Summary of All Outputs

| # | Output | Where |
|---|--------|--------|
| 1 | Changelog section (Step 3, own PR — carries the marker) | `product-updates.md` |
| 2 | New/updated doc pages + nav + assets (Step 4, separate PR) | `armor/...`, `SUMMARY.md`, `.gitbook/assets/` |

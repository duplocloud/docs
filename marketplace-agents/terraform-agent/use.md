---
description: Work with imported environments and states. Plan, apply, destroy, edit code, push, open pull requests, resync, and use workstations.
---

# Use

Every action on this page runs as a ticket. When you start one, DuploCloud opens the agent's chat for that state so you can follow it. Select **Back** to return to the environment. Only one action runs on a state at a time. While one is running, the buttons are disabled with "LLM is currently processing another action."

## Open a state

1. Open **Terraform > Environments** and select an environment.
2. Pick a state from the **TF State** list at the top. The page remembers your choice.

The left side lists the state's resources, grouped into sections such as **Cloud Services** (with tabs like **Networking**, **Database** and **Storage**), **Kubernetes**, **Identity** and **Data Sources**. Select a resource to see its details. Common AWS, Kubernetes and DuploCloud types get a detailed view, and the rest show their Terraform attributes. Sensitive values are hidden.

The main panel has four tabs:

| Tab | What it shows |
| --- | --- |
| **Overview** | Total resources, the state backend and state file path, the branch, var files, the Terraform version, and the **Plan**, **Apply** and **Destroy** commands. Banners below them show pending changes and sync status. |
| **Plan Diff** | The latest plan: counts to add, change, destroy and replace, and each resource's changed attributes, before and after. |
| **Execution History** | Every plan and apply, with its result, diff and console output. Runs in progress stream live. |
| **Outputs** | The state's outputs, read live from the state file. Sensitive outputs show **sensitive — hidden**. |

The **Actions** menu has **Plan**, **Apply**, **Edit**, **Resync** (only when your copy is behind), **Destroy** and **Delete**.

![A state's Overview tab: resources, backend, commands and a pending changes banner](../../.gitbook/assets/terraform-agent-03-state-overview.png)

## Plan

Each state is planned once, automatically, when it's imported. To plan again:

1. Select **Actions > Plan**.
2. The dialog shows the state's var files. You can change values for this run in the editor. **Reset** puts them back. Your edits stay in the agent's copy of the repository, so they show as local changes until you push or discard them.
3. Select **Plan**.

When the plan finishes, the **Overview** shows a pending changes banner if anything would change. Select **Show** to open **Plan Diff**.

![The Plan Diff tab listing resources to create and replace, with the Apply button](../../.gitbook/assets/terraform-agent-04-plan-diff.png)

If the state file in S3 changes after your plan (for example, someone applied from a laptop), the banner says the diff is stale. Select **Refresh Plan**.

## Apply

1. Check the plan on **Plan Diff**.
2. Select **Apply** (on **Plan Diff**, or **Actions > Apply**) and confirm.

The agent runs the state's apply command. Afterwards, it plans again so the banner clears. If the apply fails, the state shows **Failed** with the reason, and **Execution History** has the console output. Run **Plan** to see what's left.

{% hint style="warning" %}
Apply runs the state's **Apply** command as shown on the **Overview**. In most repositories this is `terraform apply -auto-approve`, which applies a fresh plan rather than the saved one. If the code or the cloud changed since your plan, run **Plan** again first.
{% endhint %}

## Destroy

1. Select **Actions > Destroy**.
2. Type the state's name to confirm, then select **Destroy**.

This runs the state's destroy command and deletes every resource the state manages. It can't be undone.

**Delete** is different: it removes the state from DuploCloud and leaves your cloud resources and code alone.

## Change the code

1. Select **Actions > Edit**.
2. Under **What change should the LLM make?**, describe the change, for example `Enable multi-AZ NAT gateways` or `Add an S3 bucket called analytics with versioning on`.
3. Select **Edit & plan**.

The agent reads the module, makes the change inside this state's root module only, then runs `terraform fmt`, `validate` and `plan`. If your request is unclear, it asks in the chat. It stops at the plan: nothing is applied or pushed. Review the result on **Plan Diff**, then apply it to test, push it, or open a pull request.

You can also ask in the state's chat, for example `Modify the RDS instance class to db.t3.small`.

![The Edit code dialog with a change described in plain language](../../.gitbook/assets/terraform-agent-05-edit-dialog.png)

## Push your changes

When your copy has changes that aren't in Git (from an edit, a var file change, or `terraform init` updating the lock file), the **Overview** shows "You have local changes that aren't on remote". Select the expand icon to see `git status` and `git diff`.

1. Select **Commit & Push**.
2. Choose where to push:
   - **New feature branch** (recommended): enter a branch name, such as `fix-vpc-tags`.
   - **Commit directly to** the branch your copy is on.
3. Select **Commit & Push**.

The agent commits everything and pushes to that one branch only. If the branch has new commits on the remote, the push is refused and the state shows **Blocked**. Resync first, then push again.

## Open a pull request

Ask in the state's chat: `Open pull request: Add analytics bucket`. The agent asks you to confirm, then:

1. Creates a branch named `tf-edit/<state>-<date>-<time>` from your copy.
2. Commits your changes and pushes the branch.
3. Opens a pull request (GitHub), merge request (GitLab) or pull request (Bitbucket) into the deployment's **Git Reference**, and replies with its link.

The agent never merges. Review and merge on your Git host. Once the branch is merged, the state shows "Branch ... has been merged". Select **Switch to** the default branch to move your copy back, pull, and plan.

## Stay in sync

The agent keeps its own copy of the repository for each state. It doesn't pull on its own, so your work-in-progress is never overwritten. The **Overview** banners tell you what to do:

| Banner | What to do |
| --- | --- |
| "Local copy is N commit(s) behind remote." | Select **Resync** to pull and plan again. |
| "You have local changes that aren't on remote" | **Commit & Push**, or open a pull request. |
| "Your local edits conflict with remote changes" | Resync will stop with **Blocked**. Push or discard your edits first (ask the agent in chat). |
| "Branch ... has been merged to ..." | Select **Switch to** the default branch. |
| "State file was modified ... after the latest plan" | Select **Refresh Plan**. |

When your copy is behind and you start **Plan**, **Apply** or **Destroy**, the dialog asks whether to resync first or run against your copy as it is.

## Work across modules with a workstation

A state's **Edit** changes one root module. For a change that spans several modules, such as a new service that needs network, database and application changes, open a workstation: a personal copy of the whole repository on its own branch.

1. Open the environment and select **Workstations** in its menu.
2. Select **Open workstation** and fill in:
   - **Feature name**, for example `add-payments-service`.
   - **Branch name** (optional). It defaults to `feature/<feature name>`.
   - **Work items**: describe what you want changed.
3. Select **Create workstation**.

The agent clones the repository, creates the branch, makes the changes you described, and stops. From there, work in the chat: ask for more edits, a plan or apply in a given module, a push, or a pull request. The agent asks before it runs each command.

An environment can have up to five active workstations. Select **End** when you're done. **Show closed** lists ended ones.

![The Open workstation form with a feature name, branch name and work items](../../.gitbook/assets/terraform-agent-06-open-workstation.png)

## Re-import a repository

To pick up new modules or environments, or to switch branch, open the deployment, select **Edit**, change the **Git Reference**, **Environment Names** or **Cloud Scopes**, and select **Save Changes**. The agent walks the repository again and asks you to confirm what changed. Environments you skipped before stay skipped. Name and repository can't be changed. You can't edit while an import is running.

## Delete

Delete from the bottom up. None of these touch your cloud resources or your repository:

1. Each state: **Actions > Delete**. Not possible while an action is running.
2. The environment: **Delete** in its menu. This also deletes any states it still has, after you confirm.
3. The deployment: **Delete** in its menu. It can only be deleted once it has no environments.

To remove the cloud resources too, run **Destroy** on each state before you delete it.

## Use the agent's chat

Each state has its own chat. Besides the actions above, it understands:

| Type | What happens |
| --- | --- |
| `Run plan` | Plans the state. |
| `Run apply` | Applies straight away. Check the plan first. |
| `Run destroy` | Asks you to confirm, then destroys. |
| `Modify <change>` or `Edit terraform: <change>` | Edits the code and plans. |
| `Push` | Asks you to confirm, then commits and pushes to the deployment's **Git Reference**. |
| `Open pull request: <title>` | Asks you to confirm, then opens a pull request. |
| `Resync` | Pulls from the remote and plans again. |

{% hint style="warning" %}
`Push` in chat pushes to the deployment's **Git Reference**, which is often `main`. To push to a feature branch, use **Commit & Push**, or open a pull request.
{% endhint %}

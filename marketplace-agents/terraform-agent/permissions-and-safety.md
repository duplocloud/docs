---
description: What the Terraform Agent can read and change, what needs confirmation, and who can do what.
---

# Permissions and Safety

## What it can read and change

The Terraform Agent acts in AWS with the credential of the deployment's AWS scope, and in Git with the token of its source control scope. It can only do what those identities are allowed to do.

| | What it does |
| --- | --- |
| **Reads** | Your repository at the chosen Git reference. Your state files in S3. Resources your code manages, when Terraform plans. Kubernetes resources, through an EKS scope if you add one. |
| **Changes in your cloud** | Whatever your Terraform code describes, when someone applies or destroys a state. |
| **Changes in your repository** | Commits and pushes to the branch you choose, and opens pull requests. Commits are authored as **DuploCloud AI Helpdesk**. |
| **Changes in DuploCloud** | Stores deployments, environments and states, with plan and apply history. |
| **Never** | Merges a pull request. Pulls into your copy without you asking. Applies, destroys or pushes on its own. Edits files outside the state's root module (except in a workstation, which covers the whole repository). Destroys cloud resources when you delete a deployment, environment or state. |

## What needs confirmation

| Action | How it's confirmed |
| --- | --- |
| **Plan** | None. A plan changes nothing. |
| **Edit** | None. An edit changes files in the agent's copy and stops at a plan. Nothing reaches your cloud or your repository. |
| **Apply** | Clicking **Apply** and confirming the dialog. In chat, `Run apply` runs straight away. |
| **Destroy** | Typing the state's name. In chat, the agent asks you to reply `yes`. |
| **Commit & Push** | Choosing the branch in the dialog. |
| **Push** and **pull request** from chat | The agent asks you to reply `yes`. If nobody answers within about a minute, it cancels. |
| **Import** | When more than one environment is found, or the list changed, you confirm in chat before anything is saved. |
| Workstation commands | The agent asks before it runs each command. |

## Who can do what

Access follows DuploCloud access control on the workspace. Each deployment, environment and state sits under the workspace's **terraform** category, so you can grant access to all of them or to one deployment.

| Capability | Viewer | Terraform operator | Administrator |
| --- | :---: | :---: | :---: |
| See deployments, environments, states, resources, plans, history and outputs | Yes | Yes | Yes |
| Create, edit and delete deployments, environments and states | No | Yes | Yes |
| Plan, apply, destroy, edit, push, resync (**`terraform.execute`**) | No | Yes | Yes |
| Open and end workstations (**`terraform.workstation`**) | No | If granted | Yes |
| Start, stop and restart an EC2 host, or open an SSM session, from its resource page (**`aws.runState`**, **`aws.hostSession`**) | No | If granted | Yes |
| Read Kubernetes secret values (**`secret.read`**) and get temporary Kubernetes access (**`k8s.jit`**) | No | If granted | Yes |

**`terraform.execute`** is one permission for every state action. Someone who can plan can also apply and destroy. Grant it with that in mind, and protect important branches on your Git host so pushes have to go through review.

## Safety checks

- **One action at a time.** A state runs one action at a time. A second request is refused until the first finishes.
- **Your copy isn't overwritten.** The agent never pulls without you asking. **Resync** stops with **Blocked** instead of overwriting edits that conflict with the remote.
- **One branch per push.** **Commit & Push** pushes only the branch you chose. A push the remote rejects stops with **Blocked** and asks you to resync.
- **Stale plans are flagged.** If the state file changes after your last plan, the **Overview** tells you to plan again.
- **Edits stay in scope.** A state's edit changes only files in its root module, and ends at a plan.
- **Stuck runs end.** If the agent's chat stops or an action runs over an hour, the state or deployment is set to **Failed** with the reason, within about a minute.
- **Workspace scopes only.** A deployment can only use scopes attached to its workspace.
- **Credentials are not shown.** AWS, Git and DuploCloud credentials are written into the ticket for the run and never shown in the chat, the plan or the history. The agent is told never to read them, and authenticates Git through a helper so the token isn't stored in the repository's remote URL.
- **Sensitive values are hidden.** Sensitive outputs and sensitive attributes in the plan diff are hidden. Kubernetes secret values are hidden unless the user has **`secret.read`** and selects **Reveal Values**.

## Limits you should know

- **Apply runs a fresh plan.** **Apply** runs the state's apply command (usually `terraform apply -auto-approve`), not the saved plan. If something changed since your plan, the apply can differ from the diff you reviewed. Plan again right before you apply.
- **Console output is shown as Terraform prints it.** Terraform hides values marked sensitive. Values that aren't marked sensitive in your code can appear in **Execution History**.
- **Chat `Push` goes to the deployment's Git reference.** Use **Commit & Push** or a pull request to work on a feature branch.
- **No drift checks on a schedule.** Drift shows when someone plans.
- **Deleting doesn't destroy.** Run **Destroy** first if you want the resources gone.

## AI and data handling

The agent runs in a ticket with your repository, the state's settings, and short-lived credentials for the run. It reads your code and the output of Terraform and Git commands, and sends them to the workspace's AI model to decide what to do. Plan and apply results are stored in DuploCloud for **Execution History**. State files are read live from S3 each time and not stored.

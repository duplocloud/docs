---
description: Common problems with the Terraform Agent and how to fix them.
---

# Troubleshooting and FAQ

## Statuses

| Status | On a deployment | On a state |
| --- | --- | --- |
| **Pending** or **Provisioning** | The agent is reading the repository and your AWS account. | An action is running. |
| **Awaiting Approval** | The agent found more than one environment, or the list changed. Select **Review** and reply in the chat. | |
| **Blocked** | The agent needs an answer, such as a scope or role ARN for a provider alias. Read the reason and answer in the chat. | A resync hit a conflict, or a push was rejected. Read the reason on the state. |
| **Failed** | The import stopped. The reason is shown on the deployment. | The last action failed. **Execution History** has the console output. The next successful action clears it. |
| **Ready** | Imported. | The last action succeeded. |

## Common problems

| What you see | What it means | What to do |
| --- | --- | --- |
| **Source-control provider '...' has unsupported type '...'** | The scope's provider isn't GitHub, GitLab or Bitbucket. | Use a GitHub, GitLab or Bitbucket scope. |
| The import fails to clone the repository | The **Git Repository** path is wrong, or the token can't read it. | Check the path (`org/repo`, or `group/subgroup/repo` on GitLab) and the scope's token. The repository can't be changed after creation, so delete the deployment and create it again with the right path. |
| "State file at ... is unreachable" | The AWS scope can't read the S3 state file. | Give the scope's identity `s3:GetBucketLocation` and `s3:GetObject` on the bucket. See [AWS permissions](set-up.md#aws-permissions). |
| **Only 's3' is supported** | A module uses a backend other than S3. | Those modules can't be imported. |
| The deployment fails with "Chat session ended without completion" | The agent's chat stopped before the import finished. | Edit the deployment and select **Save Changes** to run the import again. |
| "Extraction timed out" or "Action timed out" | The run took longer than an hour. On a state you imported over an hour ago, an action can also show this for a minute while it's still running. | Check **Execution History** before you try again: a run that's still going finishes there with its real result. For a large repository, import a few environments at a time with **Environment Names**. |
| "Ticket ... is currently running" when you edit a deployment | An import is still running. | Wait for it to finish. |
| The deployment can't be deleted | It still has environments. | Delete its environments first. |
| A state can't be deleted | An action is running on it. | Wait for it to finish. |
| "LLM is currently processing another action" | An action is already running on this state. | Wait. The buttons come back when it finishes. |
| Plan fails with "Error acquiring the state lock" | Someone else holds the lock, or the identity can't write to the DynamoDB lock table. | Wait and retry. If it persists, check `dynamodb:PutItem` on the lock table, and any AWS Organizations policy that blocks writes in that region. |
| Apply or destroy fails with an AWS access error | The scope's identity can read but not change the resources. | Give it write permissions, or keep the state to plans. |
| "Push rejected — the remote has new commits. Resync first, then push." | Someone pushed to the branch since your copy was made. | Select **Resync**, then push again. |
| Resync shows **Blocked** with a conflict | Your local edits change the same lines as the new commits. | Push your edits to a new branch first, or ask the agent in chat to discard them, then resync. |
| "You have uncommitted local edits — commit, push, or stash them before switching to ..." | You selected **Switch to** with unpushed changes. | Push them, or ask the agent to discard them, then switch. |
| "You have local changes that aren't on remote" right after import | `terraform init` updated `.terraform.lock.hcl`. | Push it with **Commit & Push**, or ignore it. |
| "Nothing to open a PR for — working tree clean." | There's nothing new to put in a pull request, often because the changes were already pushed. | If you pushed to a feature branch, open the pull request on your Git host. |
| "Maximum of 5 active workstations reached" | The environment has five open workstations. | **End** one you no longer need. |
| A plan shows changes nobody made | Someone changed the resources outside Terraform (drift), or your branch differs from what was applied. | Read **Plan Diff**. Apply to put the resources back as the code says, or change the code to match. |

## FAQ

**Does it replace my CI/CD pipeline?**
No. It works on the same repository and state. Pushes and pull requests go through your normal review. If your pipeline also applies, coordinate so both don't apply the same state at once. The S3 lock prevents two applies running together.

**Can I use it with Azure, Google Cloud or Terraform Cloud?**
Not in this version. It needs an AWS scope and S3 state.

**Does deleting a deployment remove my infrastructure?**
No. Deleting only removes it from DuploCloud. Run **Destroy** on each state first if you want the resources gone.

**Why did Apply change something that wasn't in the diff?**
Apply runs a fresh plan. If the code or the cloud changed since your last plan, the apply includes that. Plan again right before you apply.

**Which Terraform version does it use?**
The one your code asks for, detected at import and installed for each state. Each state's **Overview** shows it.

---
description: What you need before you start, how to activate the Terraform Agent, connect your Git host and AWS account, and import your first repository.
---

# Set Up

Activating the agent and connecting Git and AWS is a job for a DuploCloud administrator. Importing a repository can be done by any user who can create resources in the workspace.

## Before you start

- Requires DuploCloud AI platform 1.1.0 or later.
- A **Terraform repository** on github.com, gitlab.com or bitbucket.org, with one or more root modules that have been applied.
- **State in Amazon S3.** Each root module needs an `s3` backend. A DynamoDB lock table is fine. Other backends aren't supported.
- An **AWS account** where those states and resources live, and an AWS identity DuploCloud can use there. See [AWS permissions](#aws-permissions).
- A **Git token** that can read the repository. To push changes and open pull requests, it also needs write access. Use a token for a service account rather than a person's own token.

## 1. Activate the Terraform Agent

1. Open **Marketplace > Agent Marketplace** and find **Terraform Agent**. Search for `Terraform`, or filter on **Provisioning & IaC**.
2. Select **Activate**. See [Agent Marketplace and Buying Agents](../../getting-started/marketplace.md) for what happens next.
3. When it finishes, a **Terraform** section with **Deployments** and **Environments** appears in the left menu. The app uses the shorter name **Terraform** for this agent.

## 2. Connect your Git host

Add your Git host as a provider, add a credential, and create a scope, as described in [GitHub](../../getting-started/integrating-providers/github.md), [GitLab](../../getting-started/integrating-providers/gitlab.md) or [Bitbucket](../../getting-started/integrating-providers/bitbucket.md). Limit the scope to the repositories the agent should see. Then attach the scope to the workspace.

The agent uses the scope's token for every clone, push and pull request. Commits are made as **DuploCloud AI Helpdesk**, and your Git host shows the pushes and pull requests as the token's owner.

## 3. Connect your AWS account

Add AWS as a cloud provider, add a credential, and create a scope, as described in [Connecting AWS to DuploCloud](../../getting-started/integrating-providers/amazon-web-services-aws.md). Attach the scope to the workspace.

Optional scopes you can add to the same deployment:

- An **EKS scope**, for live status, logs and shell access on Kubernetes resources your Terraform manages. See [Amazon EKS](../../getting-started/integrating-providers/amazon-elastic-kubernetes-service-eks.md).
- A **DuploCloud scope**, if your modules use the DuploCloud Terraform provider. The agent passes its host and token to the provider.

### AWS permissions

The AWS scope's identity is used both to read your state and to run Terraform, so it needs:

| Used for | What it needs |
| --- | --- |
| Reading state during import and on the state pages | `s3:GetBucketLocation` and `s3:GetObject` on the state buckets |
| `terraform plan` | Read access to every resource the modules manage, `s3:ListBucket` and `s3:GetObject` on the state bucket, and `dynamodb:GetItem`, `dynamodb:PutItem` and `dynamodb:DeleteItem` on the lock table if you use one |
| `terraform apply` and `destroy` | Permission to create, change and delete the resources the modules manage, and `s3:PutObject` on the state bucket |

If you only want to look and plan, a read-only identity plus the state bucket and lock table permissions is enough. Apply and destroy then fail with an AWS access error, and nothing changes.

{% hint style="info" %}
If a provider in your code assumes a role in another account, the identity also needs `sts:AssumeRole` on that role. The import asks you for the role ARN if it can't read it from the code.
{% endhint %}

## 4. Import your repository

{% stepper %}
{% step %}
## Open the form

Open **Terraform > Deployments** and select **Create deployment**.
{% endstep %}

{% step %}
## Fill it in

| Field | What to enter |
| --- | --- |
| **Name** | 2 to 60 characters, starting with a letter, for example `infra-prod`. Can't be changed later. |
| **Description** | Optional. |
| **Source Control Scope** | The Git scope from step 2. |
| **Cloud Scopes** | The AWS scope first, then any EKS or DuploCloud scopes. The first scope must be AWS. |
| **Git Repository** | `organization/repository`, for example `my-org/infra`. GitLab subgroups work: `group/subgroup/repo`. Can't be changed later. |
| **Git Reference** | The branch, tag or commit to import, for example `main`. |
| **Environment Names** | Optional. A comma-separated list such as `prod, staging`, to import only those environments. Leave it empty to import all of them. |
| **Skills** | Optional. Extra skills for the agent to use. |

![The Create Terraform Deployment form, filled in for a GitHub repository](../../.gitbook/assets/terraform-agent-01-create-form.png)
{% endstep %}

{% step %}
## Import

Select **Import**. The deployment opens with status **Pending**, then **Provisioning**, while the agent reads the repository and your AWS account. Select **Track Status** to follow it in the agent's chat. An import usually takes a few minutes.
{% endstep %}

{% step %}
## Answer the agent

If the agent finds a single environment and has everything it needs, it saves without asking. Otherwise it stops and asks you in the chat:

- **Confirm the environments.** If it found more than one environment, or the list changed since the last import, the deployment shows **Awaiting your approval**. Select **Review**, then reply `yes` to import them all, or `skip <name>` to leave one out.
- **Missing information.** If a provider alias needs a scope or a role ARN, or a state file can't be read, the deployment shows **Provisioning blocked** with the question. Answer it in the chat.

When it asks you to confirm, the chat shows a preview, **Extracted Environments**, with each environment, its states and their resources.
{% endstep %}

{% step %}
## Check the result

When the status is **Ready**, the deployment's **Result** view shows how many environments were imported and skipped. The **Extracted Environments** and **Skipped Environments** tabs list them. Each state is planned straight away. Open **Terraform > Environments** to see them.

![A deployment's Result view with status Ready and one extracted environment](../../.gitbook/assets/terraform-agent-02-deployment-result.png)
{% endstep %}
{% endstepper %}

## How your repository is read

- A **root module** is a folder you run `terraform init` and `apply` in, with its own backend and state. Reusable modules under `modules/` are not imported on their own.
- Root modules are matched to **environments** by workspace, var file and state path. For example, `network` and `application` modules both applied with `envs/dev.tfvars` become one `dev` environment with two states.
- For each state, the agent writes down three commands: **Plan**, **Apply** and **Destroy**. They run from the repository root, exactly as written, and include their own `cd`, `terraform init`, workspace selection and `-var-file`. If your repository uses a wrapper (Terragrunt, `make`, or a script), the commands call it instead. The **Overview** tab shows the commands for every state.
- The Terraform version is read from your code and installed for each state, so states on different versions don't clash.
- Repositories generated by DuploCloud (with `scripts/_env.sh` and `config/<tenant>` folders) are recognised directly, which makes the import faster.

To pick up new modules or environments later, edit the deployment and save (see [Use](use.md#re-import-a-repository)).

## Give people access

The Terraform Agent uses DuploCloud access control on the workspace. In **Administration** → **Access Control**, give each group a permission set:

| Who | Grant | They can |
| --- | --- | --- |
| Viewers | Read on the workspace | See deployments, environments, states, resources, plans, history and outputs. |
| Terraform operators | Also create and change resources in the workspace, and the **`terraform.execute`** action | Import repositories, and plan, apply, destroy, edit, push and resync states. |
| Developers who use workstations | The **`terraform.workstation`** action | Open and end workstations. |

`terraform.execute` covers every state action, from plan to destroy. Give it only to people you trust to apply. See [Permissions and Safety](permissions-and-safety.md#who-can-do-what).

## Check it works

| Check | Where | You should see |
| --- | --- | --- |
| The import worked | **Terraform > Deployments** | Status **Ready**, and the environments listed under **Result**. |
| States were planned | **Terraform > Environments**, then an environment | Each state shows a plan in **Execution History**. "No changes" means your code matches what's deployed. |
| The agent can read state | A state's **Overview** | **Total resources** matches what you expect, and the resource tabs on the left are filled. |

Next: [Use](use.md).

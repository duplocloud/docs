---
description: Run your existing Terraform with AI. Plan, apply and open pull requests.
icon: robot
---

# Terraform Agent

Connect a Terraform repository and your AWS account. The Terraform Agent reads your code and its S3 state, finds each environment you've deployed, and lists them with their resources. For any state, it runs a plan and shows the diff, and applies or destroys only when you ask. Describe a change in plain language and it edits the code and plans it. When you're happy, push it to a branch or have it open a pull request for you to merge.

{% hint style="warning" %}
The Terraform Agent runs `terraform apply` and `terraform destroy` against your real infrastructure, and pushes commits to your repository. Nothing is applied, destroyed or pushed until someone clicks the button for it or confirms in chat. See [Permissions and Safety](permissions-and-safety.md).
{% endhint %}

These pages describe the Terraform Agent version 2.0.0.

## What it does

1. **Imports your repository.** It walks the repository for root modules, reads each module's S3 backend, checks which states exist in your AWS account, and groups them into environments. If it finds more than one environment, it shows a preview and you confirm before anything is saved.
2. **Shows each state's resources.** Resources are grouped into tabs such as **Networking**, **Database** and **Kubernetes**, with a detail view for common AWS, Kubernetes and DuploCloud resource types.
3. **Plans automatically.** Each state is planned as soon as it's imported. A banner shows when there are pending changes, and the **Plan Diff** tab shows every attribute that would change.
4. **Applies and destroys when you click.** **Apply** runs the state's apply command. **Destroy** asks you to type the state's name first.
5. **Edits code from a plain-language request.** Describe the change ("add a read replica to the dev database"). The agent edits the module, runs `terraform fmt`, `validate` and `plan`, and stops at the plan for you to review.
6. **Pushes and opens pull requests.** **Commit & Push** sends your changes to a new feature branch or to the branch you're on. In chat, ask the agent to open a pull request on GitHub, GitLab or Bitbucket. It never merges.
7. **Keeps your copy in sync.** Banners tell you when the repository has new commits, when you have unpushed changes, when the state file changed after the last plan, and when your feature branch has been merged.
8. **Workstations for bigger changes.** Open a personal checkout of the whole repository to make a change that spans several modules, and ship it as one pull request.

Every action runs as a ticket, with the full agent transcript.

## Who it is for

Platform and DevOps teams whose infrastructure already lives in Terraform, and who want to plan, apply and change it from DuploCloud with AI help, without moving to a new resource model.

## Infrastructure Agent or Terraform Agent?

- Use the **Terraform Agent** when your infrastructure is already defined in Terraform. It works on your existing code and state, and every change goes through `terraform plan` and your Git repository.
- Use the [Infrastructure Agent](../infrastructure-agent/README.md) to build and run infrastructure through DuploCloud's own resource model, without writing Terraform.

## Where to find it

The Marketplace lists this agent as **Terraform Agent**. In the app it's called **Terraform**: after activation, a **Terraform** section appears in the left menu.

| Menu item | What it is |
| --- | --- |
| **Deployments** | The repositories you've imported. Create, edit and delete them, and see what each import found. |
| **Environments** | The environments found in those repositories. Open one to work with its states: resources, plans, applies, outputs and history. |

Deployments, environments and states belong to the workspace they were created in.

## What it works with

| | |
| --- | --- |
| Cloud | AWS. A Kubernetes (EKS) scope can be added for live status of Kubernetes resources. Modules that use the DuploCloud Terraform provider are supported. |
| State backend | Amazon S3 (with or without a DynamoDB lock table) |
| Git hosts | GitHub (github.com), GitLab (gitlab.com) and Bitbucket (bitbucket.org) |
| Terraform | The version your code was written for, detected at import. Wrappers such as Terragrunt, `make` or your own scripts work if they accept the plan file arguments (see [Set Up](set-up.md#how-your-repository-is-read)). |
| Not covered | Other clouds, other state backends (Azure Storage, GCS, Terraform Cloud and others), OpenTofu, and drift detection on a schedule. |

## In this section

| Page | What it covers |
| --- | --- |
| [Set Up](set-up.md) | What you need, how to activate the Terraform Agent, connect Git and AWS, and import your first repository. |
| [Use](use.md) | Work with environments and states: plan, apply, destroy, edit code, push, open pull requests, resync, and use workstations. |
| [Permissions and Safety](permissions-and-safety.md) | What it can read and change, what needs confirmation, and who can do what. |
| [Troubleshooting and FAQ](troubleshooting.md) | Statuses, error messages and how to fix them. |

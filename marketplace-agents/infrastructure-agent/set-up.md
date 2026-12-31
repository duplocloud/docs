---
description: >-
  What you need before you start, how to activate the Infrastructure Agent, and
  how to connect the cloud accounts it manages.
---

# Set Up

Activating the agent and connecting cloud accounts is a job for a DuploCloud administrator. After that, anyone with access can create networks, clusters and environments.

## Before you start

- **DuploCloud AI platform 1.1.0 or later.** Version 2.0.0 of the agent doesn't install on earlier platform versions.
- **A cloud account the agent can work in**, connected to DuploCloud as a provider with a scope attached to your workspace. The agent can only do what that account's credentials allow. To build new infrastructure, the credentials need write access. See [What it needs in your cloud](permissions-and-safety.md#what-it-needs-in-your-cloud).
- Optionally, **MCP servers** for anything else the agent should reach, such as a monitoring platform or a ticketing system. See [Integrating MCP Servers](../../getting-started/integrating-mcp-servers/).

| Connection | Needed? | What the agent uses it for |
| --- | --- | --- |
| AWS, Azure or Oracle Cloud | Required, one or more | Create, read, change and delete resources in that account. You pick it as the **Account (Scope)** when you create a network. |
| Kubernetes | Optional | Register a cluster you already run (**Kubernetes only**). For clusters the agent builds, it creates this connection itself. |
| MCP servers | Optional | Anything else the agent should read when you ask it about a resource. |

## Activate the Infrastructure Agent

1. Open **Marketplace > Agent Marketplace** and find **Infrastructure Agent**.
2. Select **Activate**. See [Agent Marketplace and Buying Agents](../../getting-started/marketplace.md) for what happens next.
3. When it finishes, the left menu has **Infrastructure**, with **Network**, **Plans**, **Cluster**, **Environments** and **Faults**.

## Connect a cloud account

Add each cloud account as a provider, then attach a scope from it to the workspace you work in. A scope can narrow the provider to the regions or resources the agent may use.

{% content-ref url="../../getting-started/integrating-providers/" %}
[Integrating Providers](../../getting-started/integrating-providers/)
{% endcontent-ref %}

- **AWS:** see [Amazon Web Services (AWS)](../../getting-started/integrating-providers/amazon-web-services-aws.md). Use credentials that can create the resources you plan to build: VPCs, EKS clusters, IAM roles, KMS keys and CloudFormation stacks for a new network and cluster. To run workloads on clusters the agent builds, connect the account with an IAM role, not access keys: the agent uses that role to connect to the cluster and install its add-ons.
- **Azure:** the service principal needs **Owner** or **User Access Administrator** on the subscription, because each resource group's managed identity gets its own role assignments.
- **Oracle Cloud (OCI):** the credentials need to manage networking, OKE, compartments and Resource Manager stacks in the tenancy.

You can attach several cloud accounts to one workspace. Each network belongs to one of them, and everything built on that network uses the same account.

## Check that it works

Open **Infrastructure > Network**, select **Create network**, and pick the **Cloud**. The **Account (Scope)** list shows that cloud's scopes attached to the workspace. If it's empty, the workspace has no scope for that cloud yet.

## Grant access

Administrators can do everything. Other users need access to the workspace, and to the scopes they pick. See [Permissions and Safety](permissions-and-safety.md#who-can-do-what).

Next: [Use](use.md), or follow [Get Started on AWS](get-started-aws/README.md) step by step.

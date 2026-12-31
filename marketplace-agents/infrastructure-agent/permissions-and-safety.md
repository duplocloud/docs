---
description: >-
  What the Infrastructure Agent creates, changes and deletes in your cloud
  accounts, the permissions it needs there, and the safeguards around deletion.
---

# Permissions and Safety

## What it can read and change

The agent works through the cloud account you pick for each network, and the Kubernetes connection of each cluster. It can only do what their credentials allow.

| | What it does |
| --- | --- |
| **Reads** | The resources in the cloud accounts and Kubernetes clusters attached to your workspace, to plan its work, check its results and answer your questions. |
| **Changes in your cloud** | Creates, updates and deletes the networks, clusters, cluster add-ons, resource groups and resources you ask for. On AWS it uses CloudFormation stacks, on Azure ARM deployments, and on Oracle Cloud Resource Manager (Terraform) stacks. Simpler resources, such as queues, buckets and secrets, are created through the cloud's API. |
| **Changes in your clusters** | Creates and deletes namespaces, workloads, config maps, secrets, storage, Helm and Flux resources and ingresses. Installs add-ons such as Flux, external-dns, the cluster autoscaler and the AWS Load Balancer Controller on clusters it builds. |
| **Changes in DuploCloud** | Stores each resource with what you asked for and what was provisioned. When it builds a cluster, it adds a Kubernetes connection for that cluster to your workspace. |
| **Never** | Creates anything when you import a network. Deletes an imported network or cluster: deprovisioning one only detaches it (see [What it deletes](#what-it-deletes)). |

When you open a ticket with **Ask the Agent**, the agent works with the same credentials, so it can do whatever you ask that they allow. Read its plan before you approve a change.

## What it needs in your cloud

The credentials of the cloud account you connect decide what the agent can do. Connecting an account with read-only credentials is enough to import a network and ask the agent about your resources. To build new infrastructure, it needs write access.

| Cloud | What the credentials need |
| --- | --- |
| **AWS** | Create and delete CloudFormation stacks, and everything those stacks hold: VPCs, subnets, NAT and internet gateways, EKS clusters and node groups, IAM roles and policies, KMS keys, security groups, and the AWS services you create in resource groups. |
| **Azure** | **Owner** or **User Access Administrator** on the subscription, so each resource group's managed identity can get its role assignments. Peering a VNet needs **Contributor** or **Network Contributor** on both subscriptions. |
| **Oracle Cloud (OCI)** | Manage virtual networks, OKE clusters and node pools, compartments and Resource Manager stacks in the tenancy. |

Each resource group gets its own identity: an IAM role on AWS, a managed identity on Azure. The workloads and services inside the group use that identity, not the account's credentials. On AWS, every resource group's role also gets the account-wide `duplo-rg-common` policy. See [Resource Group](policy-model/resource-group.md).

## What it deletes

Deprovisioning deletes the real cloud resource, not just DuploCloud's record of it.

| What you deprovision | What happens |
| --- | --- |
| A resource you created | The agent deletes it from your cloud or cluster. |
| A **resource group** | Everything in it is deleted, then the group itself. You confirm the full list first (see below). |
| A **cluster** you built | The agent removes its add-ons first, then deletes the cluster and its node groups. |
| A **network** you built | The agent deletes the VPC, VNet or VCN and everything in it. |
| An **imported network** | Only DuploCloud's record. Your network stays as it is. |
| An **imported cluster** | The agent removes the add-ons it installed and the Kubernetes connection it created. The cluster itself stays. |
| A **Kubernetes-only** cluster | Can't be deprovisioned. Delete the registration instead: nothing in the cluster changes. |

## Safety checks

- **Dependants first.** You can't deprovision a network while a cluster or resource group uses it, or a cluster while a resource group uses it. Deprovision those first.
- **Confirm the whole resource group.** Deprovisioning a resource group lists every resource in it. You select all of them to confirm, and the request is refused if any is missing. A resource group comes down with everything in it or not at all.
- **Delete protection.** Resource groups and namespaces start with delete protection on, and **Deprovision** stays greyed out while it's on. Confirming a resource group's full list overrides the protection of the resources inside it. RDS databases have their own **Deletion protection** setting.
- **Approval before risky changes.** Replacing an ElastiCache cluster waits for your approval in the ticket. Creating resources doesn't: provisioning starts as soon as you submit the form. See [When the agent needs you](use.md#when-the-agent-needs-you).
- **One change at a time.** A resource that has a ticket running can't be changed or deprovisioned until that ticket finishes.
- **Changes are applied as a difference.** Editing a resource changes only what you edited. It isn't torn down and rebuilt.

## Who can do what

Administrators can do everything. Other users need access to the workspace and to the scopes they pick when they create a network or cluster. The **Infrastructure** menu is shown to every user of a workspace.

## AI and data handling

Networks, clusters, cluster add-ons, resource groups, plans, namespaces, node groups, RDS, ElastiCache and Azure virtual machines are provisioned by a ticket that DuploCloud's AI agent runs with a built-in skill. The ticket holds what you asked for and the cloud account to use, and every step the agent takes is in it. The agent uses the account's credentials without printing them.

Each kind of ticket has a time limit, after which the platform stops it. For example, a network has 10 minutes, an EKS or AKS cluster 30 minutes, an OKE cluster 45 minutes, and an RDS database 40 minutes. A run that goes over its limit shows as a fault.

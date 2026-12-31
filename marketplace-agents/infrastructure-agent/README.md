---
description: >-
  One agent that provisions, operates and troubleshoots cloud infrastructure on
  AWS, Azure and Oracle Cloud: networks, Kubernetes clusters, environments and
  the resources inside them.
icon: robot
---

# Infrastructure Agent

The Infrastructure Agent manages your cloud infrastructure from end to end. You describe what you want in a form, such as a network, a Kubernetes cluster or a database, and the agent provisions it, reports back, and keeps it in step with what you asked for. You can also import a network you already run, and ask the agent about any resource it manages.

It's one agent for every supported cloud. You pick the cloud account when you create a network, and everything you build on that network uses the same resource model, statuses and pages.

{% hint style="warning" %}
The Infrastructure Agent creates, changes and deletes real resources in your cloud accounts, using the credentials of the accounts you connect. Deleting a resource group deletes everything in it. See [Permissions and Safety](permissions-and-safety.md).
{% endhint %}

These pages describe Infrastructure Agent version 2.0.0.

## Supported clouds

| Cloud | Kubernetes | Cloud resources | Step-by-step guide |
| --- | --- | --- | --- |
| **AWS** | Amazon EKS | Databases, storage, messaging, serverless and more. See [Cloud Resources](policy-model/cloud-resources.md) | [Get Started on AWS](get-started-aws/README.md) |
| **Azure** | Azure Kubernetes Service (AKS) | Virtual machines, storage accounts, PostgreSQL flexible servers, Managed Redis, Key Vaults | Coming soon |
| **Oracle Cloud (OCI)** | Oracle Kubernetes Engine (OKE) | None yet | Coming soon |
| **Kubernetes only** | A cluster you already run, registered from a Kubernetes connection | None | Coming soon |

Google Cloud (GKE) isn't supported yet.

## What you can do

* **Build a network and a cluster.** Create a network (a VPC, VNet or VCN) and a managed Kubernetes cluster on it from a form. The agent provisions them and shows you every step in a ticket.
* **Import what you already run.** Attach an existing network, or register an existing Kubernetes cluster, without creating anything new.
* **Give teams their own space.** Group work into environments and resource groups. Each resource group gets its own identity, encryption key and network rules, and everything inside it inherits them.
* **Deploy and run applications.** Create namespaces, workloads, config maps, secrets, storage, Helm releases and ingresses, plus managed cloud services such as databases, queues and buckets.
* **See what's wrong.** Faults collect provisioning failures and unhealthy workloads in one place, with a link to the ticket that found them.

## Where to find it

After activation, **Infrastructure** appears in the left menu.

| Menu item | What it is |
| --- | --- |
| **Network** | Your networks, one per cloud account and region. Create one, or import one you already have. |
| **Plans** | AWS only. Shared references, such as a hosted zone, certificates and AMIs, that environments use. |
| **Cluster** | Your Kubernetes clusters, their add-ons (**Attributes**) and a live view of what runs on them. |
| **Environments** | Your environments and their resource groups. Everything you deploy, Kubernetes or cloud, lives here. |
| **Faults** | Problems found across every resource in the workspace. |

{% hint style="info" %}
Earlier versions of this agent were built into the platform and appeared as **DevOps** in the left menu. From version 2.0.0 it's a Marketplace agent, and its menu is **Infrastructure**. The pages and links you used before still work.
{% endhint %}

## Infrastructure Agent or Terraform Agent?

Both agents change your cloud infrastructure. They differ in where the definition of that infrastructure lives.

* **Infrastructure Agent:** the definition lives in DuploCloud. You fill in forms, and the agent provisions and maintains each resource through its own resource model (networks, clusters, environments, resource groups). Use it when you want DuploCloud to own the infrastructure.
* **Terraform Agent:** the definition lives in your Terraform repository. The agent imports an existing repository and runs plan and apply against it, and proposes changes as pull requests. Use it when your team already manages infrastructure as code. See [Terraform Agent](../terraform-agent/README.md).

## In this section

| Page | What it covers |
| --- | --- |
| [Set Up](set-up.md) | What you need, how to activate the agent, and how to connect your cloud accounts. |
| [Use](use.md) | Build a network, cluster and environment, deploy into a resource group, read Faults, ask the agent, and change the agent's skills. |
| [Permissions and Safety](permissions-and-safety.md) | What the agent creates, changes and deletes, the cloud permissions it needs, and the safeguards. |
| [Troubleshooting and FAQ](troubleshooting.md) | Common problems and how to fix them. |
| [Policy Model](policy-model/README.md) | Every resource the agent manages, its fields and how the resources relate. |
| [Get Started on AWS](get-started-aws/README.md) | Connect existing AWS infrastructure, or build new infrastructure step by step. |

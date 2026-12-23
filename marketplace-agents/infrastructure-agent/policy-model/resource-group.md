---
description: The isolation boundary that holds Kubernetes and cloud resources.
---

# Resource Group

A Resource Group is the isolation boundary of the Infrastructure Agent. Every resource created inside it inherits its boundaries. What it creates depends on the cloud:

| Cloud | What the Resource Group creates |
| --- | --- |
| **AWS** | An IAM role and policies (including the account-wide `duplo-rg-common` policy), security groups, a KMS key, and an EC2 key pair (when SSH access is on) |
| **Kubernetes only** | Nothing in a cloud. The group holds Kubernetes resources on the registered cluster |
| **Azure** | An Azure resource group, plus a managed identity that the group's resources use to deploy into it and to read and write Key Vault secrets |
| **Oracle Cloud (OCI)** | A compartment. Access is granted by your tenancy's IAM policies, so no identity is created |

A Resource Group holds two kinds of children:

* **Kubernetes resources**: namespaces, node groups, micro services, jobs, cron jobs, daemon sets, config maps, secrets, resource quotas, storage, Helm and Flux resources, and ingresses. See [Kubernetes Resources](kubernetes/README.md)
* **Cloud resources**: on AWS, databases, storage, serverless, messaging and more; on Azure, virtual machines, storage accounts, databases and Key Vaults. See [Cloud Resources](cloud-resources.md)

## Spec

| Field | Description |
|---|---|
| **Name** | The name of the resource group |
| **Environment** | The Environment this group belongs to |
| **Network** | The Network Baseline the group's cloud resources use. Not needed for a Kubernetes-only cluster |
| **Cluster** | The Cluster Baseline whose cluster the group's Kubernetes resources run on |
| **Region** | The cloud region |
| **Tags** | Optional. User-defined tags inherited by every resource in the group |
| **SSH Access** | AWS only. Off by default: hosts are reached through SSM Session Manager only |

## Tags

Tags set on a Resource Group are inherited by every resource inside it — applied as cloud tags (for example, **AWS tags**) on cloud resources and as **Kubernetes labels** on Kubernetes resources. Because a tag has to be valid in both systems, keys and values must satisfy the stricter of the two rule sets:

* A key may optionally carry a prefix, written `prefix/name`
* Key names, prefixes, and values must be valid Kubernetes label segments
* The `duplocloud.ai/` prefix is reserved and cannot be used
* A resource group can carry at most **50** tags

The platform stamps its own mandatory `duplocloud-ai-*` tags — workspace, environment, resource type, and managed-by — on top of whatever you set. Those are added automatically and don't count against your own tagging scheme.

{% hint style="info" %}
On Azure resource groups there is a second, separate tag list that applies only to the Azure resource group object itself, not to the resources inside it. The **Tags** field described here is the cloud-agnostic one that propagates to children.
{% endhint %}

## SSH access

On AWS, each Resource Group decides whether its EC2 hosts can be reached over SSH.

* **Off (default for new groups):** no SSH key pair is created, and the host page hides **Connection Details** and **Download Key**. Connect with **Open SSM Session**, or copy the `aws ssm start-session` command from the host's **Local SSM Access** panel.
* **On:** the group gets a shared SSH key pair for its hosts.

Change it later from the Resource Group's page. Turning SSH off asks you to confirm, because the key is deleted permanently: hosts already running keep the access they have, but their key can't be downloaded again. Turning it back on creates a new key, used by new hosts only. Resource groups created before this setting existed keep SSH on.

## Deprovisioning

Deleting a Resource Group removes every resource inside it, so the platform requires an explicit confirmation of the whole contents rather than a single click.

Requesting deprovision first returns a **preview** listing every direct child that would be destroyed. You then confirm that list in full — the request is rejected if it omits any child that the preview returned. There is no partial deprovision: a Resource Group comes down with all of its children or not at all.

Individual resources have their own safeguards:

* Resource views offer **Deprovision**, which tears down the cloud resource rather than just dropping the platform's record of it
* Resource Groups and Namespaces start with delete protection on, and **Deprovision** is disabled while it's on. Confirming a Resource Group's full contents overrides the protection of the resources inside it
* Deprovisioning an imported network removes only the platform's record of it. The network itself stays

## Dependencies

A Resource Group requires an **Environment**. Its Kubernetes resources additionally require the Environment's **Cluster Baseline**.

---
description: What Cloud Setup needs from your Azure subscription, including Claude access in Microsoft Foundry, and what it creates there.
---

# Azure

This page lists what you need in your Azure subscription and what gets created. The steps themselves are in [Deploy Your Portal to Your Cloud](README.md).

***

## Prerequisites

| Item | Notes |
| --- | --- |
| **A connected Azure provider** | An Azure **service principal** (tenant ID, client ID and client secret) attached to your workspace, with your subscription ID as its account. A token-only provider is not accepted, because a deployment outlasts a token. See [Microsoft Azure](../integrating-providers/microsoft-azure.md). |
| **Permissions** | **Owner** on the subscription, or **Contributor** plus **User Access Administrator**. Cloud Setup creates role assignments, for example for the portal's managed identity, so Contributor alone is not enough. |
| **vCPU quota** | The default cluster uses 3 nodes of 4 vCPUs each, plus one extra node during upgrades: **16 vCPUs** of the chosen VM family in the region. Many subscriptions have only 10 vCPUs per region, and some VM families have no quota in some regions. Check with `az vm list-usage -l <region>` and request more quota, or pick a smaller VM size or another family on the **Cluster** step. |
| **A region** | Everything is created in the region you choose, except the Microsoft Foundry account, which is created in a region that offers Claude (see below). |
| **Two hostnames** | One for the portal and one for the terminal. |
| **A TLS certificate** | Azure does not issue it for you. Bring a PFX file (the full chain and private key, with its password) that covers both hostnames, or an existing **Key Vault** certificate. You enter it on the **Network** step. |
| **DNS** | With **External DNS** (the default), create A records for both hostnames pointing at the gateway's public IP **after the infrastructure stage and before the application stage**. The deployment page lists both records. The portal can't finish starting until they resolve. With **Azure DNS**, Cloud Setup creates the records in your zone. |
| **Claude access in Microsoft Foundry** | See [Claude model access](#claude-model-access). |

You do not need to share Azure credentials with DuploCloud. Cloud Setup uses the provider you connected in your own DevKit.

***

## Claude model access

Your portal's agent uses Claude through **Microsoft Foundry** in your subscription. Cloud Setup creates the Foundry account and a managed identity for the portal, with access to that account only and no API keys. On first start the portal creates the Claude deployments and registers them as its models: Claude Sonnet 4.6 (the default), Claude Opus 4.7 and Claude Haiku 4.5.

Before Microsoft deploys an Anthropic model, it needs three things:

| Requirement | Details |
| --- | --- |
| **Your organization's details** | Microsoft requires the **organization name**, **industry** (for example *Technology*) and **country** (a two-letter code such as `US`) of the organization using the model, on every Anthropic deployment. Without them every deployment is refused. |
| **An eligible subscription** | Anthropic models are offered through the Azure Marketplace. Some subscription types, such as some free-trial and sponsored subscriptions, can't deploy them. |
| **Claude quota** | Each model needs quota in the Foundry region, measured in thousands of tokens per minute. The portal asks for 80 for Sonnet and Haiku and 40 for Opus, the standard quota, and uses less if that's all you have. Check it in the Foundry portal under **Quotas**, or with `az cognitiveservices usage list -l <region>`. |

{% hint style="info" %}
Enter your organization's details on the **Helpdesk** step of the Cloud Setup wizard (**Organization name**, **Industry**, **Country**). They are sent to Microsoft with the model deployments in your subscription. They are not sent to DuploCloud. The fields aren't shown if you enter your own Foundry endpoint.
{% endhint %}

The Foundry account is created in your deployment's region if it offers Claude (East US 2, West US 3 and Sweden Central do), and otherwise in East US 2.

If your subscription can't deploy Claude, the deployment still completes. See [If your portal has no LLM after deploying](README.md#if-your-portal-has-no-llm-after-deploying).

***

## What is created

| Resource | Notes |
| --- | --- |
| Resource group | Holds everything below. |
| Virtual network | Subnets for the cluster, the application gateway and private endpoints, with a NAT gateway. |
| Application gateway | Public entry point with your TLS certificate. |
| AKS cluster | Azure Linux nodes, with workload identity and the application gateway ingress controller. |
| Azure Files (NFS) | Shared storage, reached through a private endpoint. |
| Microsoft Foundry account | Keyless (no API keys), for the portal's Claude models. |
| Managed identity | The portal's identity, with access to the Foundry account only. |
| The portal | Installed with its Helm chart in the `helpdesk` namespace. |
| State storage | Resource group `duplo-helpdesk-tfstate` with one storage account per subscription: no public access, shared keys disabled, versioning on. |

You can adopt an existing resource group, network, gateway, AKS cluster or storage instead of creating them. Adopted resources are never modified. See [Use your existing network or cluster](README.md#use-your-existing-network-or-cluster).

***

## The Terraform behind it

Cloud Setup runs Terraform modules that DuploCloud publishes: [duplocloud/terraform-azure-helpdesk](https://github.com/duplocloud/terraform-azure-helpdesk). Its README describes the resources, variables and ways to adopt existing infrastructure.

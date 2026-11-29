---
description: What Cloud Setup needs from your Google Cloud project, including Claude access in Vertex AI, and what it creates there.
---

# GCP

This page lists what you need in your Google Cloud project and what gets created. The steps themselves are in [Deploy Your Portal to Your Cloud](README.md).

***

## Prerequisites

| Item | Notes |
| --- | --- |
| **A connected Google Cloud provider** | Attached to your workspace in the DevKit, with your project ID as its account. A **service account key** is the most reliable credential: a deployment runs for up to an hour, and Cloud Setup refuses to start an apply with a short-lived token that expires within 30 minutes. See [Google Cloud Platform (GCP)](../integrating-providers/google-cloud-platform-gcp.md). |
| **Permissions** | The provider's identity needs these roles on the project: `roles/serviceusage.serviceUsageAdmin`, `roles/compute.admin`, `roles/container.admin`, `roles/file.editor`, `roles/storage.admin`, `roles/iam.serviceAccountAdmin`, `roles/iam.serviceAccountUser`, `roles/resourcemanager.projectIamAdmin`, `roles/certificatemanager.owner`, and `roles/dns.admin` on the Cloud DNS zone's project if Cloud Setup manages your DNS. |
| **Billing** | Billing enabled on the project. Cloud Setup enables the APIs it needs, including Vertex AI. |
| **A region** | Everything is created in the region you choose. |
| **Two hostnames** | One for the portal and one for the terminal. |
| **DNS and a certificate** | A Google-managed certificate is issued for you. Choose how DNS is handled on the **DNS & certificate** step: **Managed** (Cloud Setup writes the records in your Cloud DNS zone), **Certificate** (use your existing Certificate Manager map) or **External**. With External, add the certificate's validation records before the application stage and the two A records when the deployment page lists them. |
| **Claude access in Vertex AI** | See [Claude model access](#claude-model-access). |

You do not need to share Google Cloud credentials with DuploCloud. Cloud Setup uses the provider you connected in your own DevKit.

***

## Claude model access

Your portal's agent uses Claude through **Vertex AI** in your project. Cloud Setup creates a dedicated service account with Vertex AI access that only the portal's backend can impersonate, so no keys are stored. The portal registers Claude Sonnet 4.6 (the default), Claude Opus 4.8 and Claude Haiku 4.5, on Vertex's global endpoint.

**Enable the Anthropic Claude models in Vertex AI Model Garden**, once per project, before you deploy:

1. In the Google Cloud console, open **Vertex AI > Model Garden** for your project.
2. Search for each model: **Claude Sonnet 4.6**, **Claude Opus 4.8** and **Claude Haiku 4.5**.
3. Open each one, select **Enable**, and accept Anthropic's terms. Google may ask for details about your organization's use of the model.

When the portal first starts, it sends Claude one tiny request before it creates the LLM provider. If the models aren't enabled, the setup log says `Claude is not enabled in Vertex AI Model Garden for project <project>`, and the deployment still completes without an LLM provider. See [If your portal has no LLM after deploying](README.md#if-your-portal-has-no-llm-after-deploying).

***

## What is created

| Resource | Notes |
| --- | --- |
| VPC | A subnet for the cluster with Cloud NAT. Nodes have no external IPs. |
| GKE cluster | Regional GKE Standard with private nodes, Workload Identity and the Gateway API. |
| Filestore | Shared storage, created when the portal starts (or use an existing share, or an in-cluster NFS server). |
| Cloud Storage buckets | For files and user data. |
| Certificate | A Google-managed certificate in a Certificate Manager map, for both hostnames. |
| Service accounts | One per portal service through Workload Identity, plus the Vertex AI service account above. No keys. |
| The portal | Installed with its Helm chart in the `helpdesk` namespace. |
| State bucket | `duplo-helpdesk-tfstate-<project ID>`. |

You can adopt an existing VPC, GKE cluster, buckets or Filestore share instead of creating them. Adopted resources are never modified. See [Use your existing network or cluster](README.md#use-your-existing-network-or-cluster).

***

## The Terraform behind it

Cloud Setup runs Terraform modules that DuploCloud publishes: [duplocloud/terraform-google-helpdesk](https://github.com/duplocloud/terraform-google-helpdesk). Its README describes the resources, variables and ways to adopt existing infrastructure.

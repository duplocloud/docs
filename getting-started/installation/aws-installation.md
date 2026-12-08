---
description: What Cloud Setup needs from your AWS account and what it creates there.
---

# AWS

This page lists what you need in your AWS account and what gets created. The steps themselves are in [Deploy Your Portal to Your Cloud](README.md).

***

## Prerequisites

| Item | Notes |
| --- | --- |
| **A connected AWS provider** | Attached to your workspace in the DevKit. See [Amazon Web Services (AWS)](../integrating-providers/amazon-web-services-aws.md). |
| **Permissions** | The provider's IAM identity must be able to create and manage VPC, EKS, IAM, S3, EFS, ACM and Route 53 resources, and read and submit Anthropic's use case form (`bedrock:GetUseCaseForModelAccess` and `bedrock:PutUseCaseForModelAccess`). A dedicated, empty account is the simplest place to start, but any account works. |
| **A region** | Everything is created in the region you choose. |
| **Two hostnames** | On a domain your company owns: one for the portal and one for the terminal, for example `helpdesk.example.com` and `xterm-helpdesk.example.com`. |
| **A Route 53 hosted zone or an ACM certificate** | A hosted zone that contains the hostnames, or an ACM certificate that covers both. A different DNS provider also works if it accepts ACM's certificate validation CNAME records, and you add the records yourself. See [Using a different DNS provider](README.md#using-a-different-dns-provider). |
| **Capacity for the cluster** | The recommended cluster uses two worker nodes. The default worker size is `t3a.large`. |
| **Claude access in Amazon Bedrock** | See [Claude model access](#claude-model-access). |

You do not need to share AWS credentials with DuploCloud. Cloud Setup uses the provider you connected in your own DevKit.

***

## Claude model access

Your portal's agent uses Claude through **Amazon Bedrock** in your account. Cloud Setup creates an IAM role with Bedrock access that only the portal's backend can assume, so no keys are stored.

On first start, the portal checks which Claude models answer in your account and registers only those. It tries Claude Sonnet 5.5, Claude Sonnet 5, Claude Opus 5.5, Claude Sonnet 4.6 and Claude Haiku 4.5, in that order, using the cross-region inference profiles for your region (`us.`, `eu.` or `apac.`). The first one that answers becomes the default. AWS makes some newer models unavailable in some accounts; if it refuses all three 5.x models, Claude Sonnet 4.6 is the default.

**Anthropic's use case details.** Anthropic requires them once per AWS account (or once for an AWS Organization, from its management account) before its Claude models answer in Amazon Bedrock. Enter them on the **Helpdesk** step of the Cloud Setup wizard: **Company name**, **Company website** (in the form `https://example.com`) and **Industry**. They are submitted to AWS from your account. They are not sent to DuploCloud. If your account already submitted them, Cloud Setup skips this.

You can also submit them yourself, before you deploy:

1. In the AWS console, open **Amazon Bedrock > Model catalog** in your deployment's region.
2. Open any Anthropic Claude model and follow the prompt to submit your use case details.
3. Wait for access to be granted. It's usually immediate.

If AWS refuses every Claude model, the portal is still deployed, without an LLM provider, and its first-start log says so. Contact AWS Support or your AWS account team to enable Claude in Amazon Bedrock for your account.

***

## What is created

| Resource | Notes |
| --- | --- |
| VPC | Public and private subnets in three zones, with a NAT gateway. |
| EKS cluster | With a managed node group. |
| EFS file system | Mount targets in the private subnets. |
| S3 buckets | For files and user data. |
| ACM certificate | For both hostnames. |
| Route 53 records | Only when you choose Route 53 mode. |
| Cluster add-ons | AWS Load Balancer Controller, EFS CSI driver, external-dns (Route 53 mode only) and the `ai-studio-efs` storage class. |
| The portal | Installed with its Helm chart in the `helpdesk` namespace, with IAM roles for its services. |
| Bedrock role | The IAM role the portal's backend assumes for Claude. |
| State bucket | `duplo-helpdesk-tfstate-<account ID>`: private, versioned and encrypted. |

You can adopt an existing VPC, EKS cluster, EFS file system, S3 bucket or set of add-ons instead of creating them. Adopted resources are never modified. See [Use your existing network or cluster](README.md#use-your-existing-network-or-cluster).

***

## The Terraform behind it

Cloud Setup runs Terraform modules that DuploCloud publishes. Read the module's README for the full list of resources and variables.

The module is [duplocloud/duplo-ai-aws-terraform](https://github.com/duplocloud/duplo-ai-aws-terraform). Its README describes the resources, variables and ways to adopt existing infrastructure.

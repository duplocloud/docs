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
| **Permissions** | The provider's IAM identity must be able to create and manage VPC, EKS, IAM, S3, EFS, ACM and Route 53 resources. A dedicated, empty account is the simplest place to start, but any account works. |
| **A region** | Everything is created in the region you choose. |
| **Two hostnames** | One for the portal and one for the terminal, for example `helpdesk.example.com` and `xterm-helpdesk.example.com`. |
| **A Route 53 hosted zone or an ACM certificate** | A hosted zone that contains the hostnames, or an ACM certificate that covers both. A different DNS provider also works, and you add the records yourself. |
| **Capacity for the cluster** | The recommended cluster uses two worker nodes. The default worker size is `t3a.large`. |
| **Claude access in Amazon Bedrock** | See [Claude model access](#claude-model-access). |

You do not need to share AWS credentials with DuploCloud. Cloud Setup uses the provider you connected in your own DevKit.

***

## Claude model access

Your portal's agent uses Claude through **Amazon Bedrock** in your account. Cloud Setup creates an IAM role with Bedrock access that only the portal's backend can assume, so no keys are stored. The portal registers Claude Sonnet 5.5 (the default), Claude Opus 5.5 and Claude Haiku 4.5, using the cross-region inference profiles for your region (`us.`, `eu.` or `apac.`).

**Submit Anthropic's use case details**, once per AWS account, before you deploy. Anthropic asks every account for them before its first Claude request:

1. In the AWS console, open **Amazon Bedrock > Model catalog** in your deployment's region.
2. Open any Anthropic Claude model and follow the prompt to submit your use case details.
3. Wait for access to be granted. It's usually immediate.

Without it, the portal is deployed and its LLM provider is created, but the first ticket fails with a Bedrock access error. Submit the form, then create the ticket again.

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

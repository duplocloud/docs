---
description: >-
  Provision or import the network that everything else runs on: a VPC on AWS,
  a VNet on Azure, or a VCN on Oracle Cloud.
---

# Network Baseline

A Network Baseline is the networking foundation of your infrastructure. Every Cluster and Environment depends on one. It's the first resource you create when building new infrastructure from scratch.

When you create a Network Baseline, you pick its **Account (Scope)**: a cloud scope attached to your workspace, on **AWS**, **Azure** or **Oracle Cloud (OCI)**. Everything you build on the network uses that cloud account.

| Cloud | What the Network Baseline creates |
| --- | --- |
| **AWS** | A VPC with public and private subnets across availability zones, internet and NAT gateways, route tables, and optional VPC flow logs |
| **Azure** | A VNet in its own resource group, with subnets, a network security group per subnet, and NAT gateways |
| **Oracle Cloud (OCI)** | A VCN and its subnets |

## Spec on AWS

{% hint style="info" %}
The fields below are for **AWS**. Azure and Oracle Cloud (OCI) use the same resource with their own fields. Their details are coming soon.
{% endhint %}


| Field | Description |
|---|---|
| **Region** | The AWS region where the VPC will be created |
| **CIDR** | The IP address range for the VPC (e.g. `10.0.0.0/16`) |
| **Availability Zones** | Number of AZs to span (1–4). Each AZ gets one public and one private subnet |
| **Subnet Prefix** | The subnet size within the VPC (e.g. `/24`) |
| **NAT Mode** | How private subnets reach the internet: **None** (no NAT), **Single AZ** (one shared NAT gateway), or **Multi AZ** (one NAT gateway per AZ for high availability) |
| **DNS** | Enable DNS resolution and DNS hostnames within the VPC |
| **VPC Flow Logs** | Capture and store network traffic metadata for auditing and analysis |
| **Mode** | **Create new**: provision a new VPC. **Import existing**: attach an existing VPC without creating any AWS resources |
| **Peer with helpdesk VPC** | Optional. Peers the VPC with the VPC your DuploCloud portal runs in, so the two can reach each other over private addresses. An administrator can turn peering off for the whole platform in system settings |

## Result on AWS

Once provisioned, the Network Baseline result includes:

| Field | Description |
|---|---|
| **VPC** | The VPC ID and CIDR block |
| **Internet Gateway** | The internet gateway attached to the VPC |
| **Subnets** | Public and private subnets, one pair per availability zone, with CIDR and AZ details |
| **NAT Gateways** | NAT gateways (if enabled), with their associated public IP addresses |
| **Route Tables** | Public and private route tables |
| **Flow Logs** | Flow log ARN (if enabled) |
| **RDS Subnet Groups** | Pre-created subnet groups for RDS databases (public and private tiers) |
| **ElastiCache Subnet Group** | Pre-created subnet group for ElastiCache clusters |

## Dependencies

A Network Baseline has no dependencies: it's the root of the resource hierarchy. It can't be deprovisioned while a Cluster or Resource Group uses it.

## Import Mode

If you already have a network, use **Import existing** to attach it to the Infrastructure Agent. You describe the network, and the agent finds its subnets, route tables, NAT gateways and internet gateway without creating or changing anything. Azure VNets and OCI VCNs can be imported the same way. Once imported, the network appears like any provisioned one, and you can build clusters and resource groups on it.

Deprovisioning an imported network only removes DuploCloud's record of it. Your network stays as it is.

{% hint style="warning" %}
An imported AWS network may not have the RDS and ElastiCache subnet groups that a provisioned one gets. Create them in your VPC, or pick one in a database's **DB Subnet Group** field, before you create a database there.
{% endhint %}

## What's next

With a Network Baseline provisioned, create a [Cluster Baseline](cluster-baseline.md) to run a Kubernetes cluster on top of it.

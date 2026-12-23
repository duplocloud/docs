---
description: Compute capacity for your cluster, as EKS node groups, AKS agent pools or OKE node pools.
---

# Node Groups

Open the Resource Group's **Kubernetes > Nodes**. What you create there depends on the cluster's cloud:

| Cloud | Node group | How it's created |
| --- | --- | --- |
| **AWS** | EKS node group | The agent provisions it through a ticket, with a CloudFormation stack, after you approve its plan |
| **Azure** | AKS agent pool | Created directly through the Azure API |
| **Oracle Cloud (OCI)** | OKE node pool. The Cluster Baseline also creates a default node pool | Created directly through the OCI API |

The fields below are for EKS node groups.

EKS node groups are managed groups of EC2 instances that provide compute capacity for the EKS cluster. Each node group defines the instance type, scaling configuration, and optional taints or labels applied to its nodes.

{% hint style="info" %}
If your Cluster Baseline uses **EKS Auto Mode**, AWS manages compute capacity automatically and node groups are not required.
{% endhint %}

## Spec

| Field | Description |
|---|---|
| **Name** | The name of the node group |
| **Instance Type** | The EC2 instance type for the nodes (e.g. `m5.large`) |
| **Minimum Nodes** | Minimum number of nodes in the group |
| **Desired Nodes** | Target number of nodes |
| **Maximum Nodes** | Maximum number of nodes (for autoscaling) |
| **Disk Size** | Root volume size in GB |
| **Taints** | Optional Kubernetes taints applied to all nodes in this group |
| **Labels** | Optional Kubernetes labels applied to all nodes in this group |

## Dependencies

Node groups require a **Resource Group** on a **Cluster Baseline**.

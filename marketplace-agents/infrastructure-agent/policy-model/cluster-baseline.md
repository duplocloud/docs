---
description: Provision a managed Kubernetes cluster (EKS, AKS or OKE) on top of a Network Baseline.
---

# Cluster Baseline

A Cluster Baseline provisions a managed Kubernetes cluster. It's the compute layer that sits on top of a Network Baseline. Resource Groups run their Kubernetes resources on it.

The cluster uses the cloud of its Network Baseline, and is placed in that network's subnets:

| Cloud | Cluster |
| --- | --- |
| **AWS** | Amazon EKS |
| **Azure** | Azure Kubernetes Service (AKS) |
| **Oracle Cloud (OCI)** | Oracle Kubernetes Engine (OKE), with a default node pool |

## Spec on AWS

{% hint style="info" %}
The fields below are for **AWS**. Azure and Oracle Cloud (OCI) use the same resource with their own fields. Their details are coming soon.
{% endhint %}


| Field | Description |
|---|---|
| **Network Source** | **Choose Network** builds on a provisioned Network Baseline: the cloud account, region, VPC and subnets come from it. **Choose VPC** lets you give a VPC and subnets directly |
| **Cluster Type** | **Standard**: an EKS cluster with node groups you manage. **Auto**: EKS Auto Mode, where AWS manages the compute |
| **Version** | The Kubernetes version. It defaults to the latest stable release, and the list loads once you pick the network |
| **API Server Visibility** | Whether the Kubernetes API endpoint is **Public**, **Private**, or **Public and Private** |
| **Control Plane Logging** | Optional. The EKS control plane logs to turn on: API Server, Audit, Authenticator, Controller Manager, Scheduler |
| **Cluster IP CIDR** | Optional. The IP range Kubernetes uses for service IPs (e.g. `172.20.0.0/16`) |
| **Add Default System Node Group** | **Standard** clusters only. Adds a managed node group named `<cluster>-system-nodes` in the private subnets, so the cluster can run its EKS add-ons such as CoreDNS. Pick an **Instance Type** (x86_64 standard families) and the **Min Size** and **Max Size** |
| **Domain Name Filter** | Optional. Route53 hosted zones in the cluster's account. When set, external-dns is turned on for these zones once the cluster is ready |

## Result on AWS

Once provisioned, the Cluster Baseline result includes:

| Field | Description |
|---|---|
| **Cluster ARN** | The unique ARN of the EKS cluster |
| **API Endpoint** | The URL of the Kubernetes API server |
| **OIDC Issuer URL** | Used for IAM Roles for Service Accounts (IRSA) |
| **Certificate Authority** | The cluster's certificate authority data |

{% hint style="success" %}
After provisioning, a Kubernetes Provider and Scope are automatically created for the cluster. The AI agent can immediately begin managing Kubernetes resources inside it without any additional setup.
{% endhint %}

## Attributes

When a cluster is ready, the agent installs its add-ons as the cluster's **Attributes**: for example Flux, external-dns, the cluster autoscaler, the AWS Load Balancer Controller, the EFS and Secrets Store CSI drivers, and metrics-server on EKS. Open the cluster's **Attributes** to choose components and settings such as external-dns domain filters. Deprovisioning a cluster removes its Attributes first.

## On the cluster's page

**Overview** shows the cluster's spec and result. **Download Kubeconfig** gives you a kubeconfig for your own tools. Below it, a live view of the cluster lists its pods, deployments, stateful sets, daemon sets, jobs, cron jobs, config maps, secrets, service accounts, services, ingresses, network policies, volumes and events.

## Use a cluster you already run

* **Import (AWS):** attach an existing EKS cluster instead of creating one. Deprovisioning an imported cluster removes the add-ons the agent installed and its Kubernetes connection, and leaves the cluster itself.
* **Kubernetes only:** register any cluster from a Kubernetes scope attached to your workspace. Nothing is provisioned. Resource groups on it hold Kubernetes resources only. A Kubernetes-only cluster can't be deprovisioned: delete the registration instead.

## Dependencies

A Cluster Baseline requires a **Network Baseline** (or, on AWS, an equivalent VPC and subnet configuration). A Kubernetes-only cluster needs only a Kubernetes scope. A cluster can't be deprovisioned while a Resource Group uses it.

## What's next

With a Cluster Baseline provisioned, create an [Environment](environment.md) and a [Resource Group](resource-group.md) that uses the cluster.

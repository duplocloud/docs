---
description: >-
  A logical grouping of Resource Groups, for a team, an application or a stage
  such as staging or production.
---

# Environment

An Environment groups the infrastructure of one team, application or stage, such as development, staging or production. It holds one or more [Resource Groups](resource-group.md), and can reference [Plans](plan.md).

An Environment is a container only: creating one provisions nothing in your cloud. The isolation, such as the IAM role, security groups and KMS key on AWS, comes from each Resource Group inside it.

## Spec

| Field | Description |
|---|---|
| **Name** | The Environment's name |
| **Description** | Optional |
| **Plans** | Optional. One or more Plans whose hosted zone, certificates and AMIs the Environment's resources can use. Create the Plans first, or edit the Environment later to attach them |
| **Metadata** | Optional key-value pairs |

## Navigation

Pick a Resource Group at the top of the Environment's page, or select **Create Resource Group**. The menu then shows that group's resources:

| Menu | What it holds |
|---|---|
| **Overview** | The Resource Group's spec and result |
| **Micro Services** | Containerized applications. See [Workloads](kubernetes/workloads.md) |
| **Kubernetes** | Namespaces, nodes, workloads, configs, storage, Helm and networks. See [Kubernetes Resources](kubernetes/README.md) |
| **Cloud Resources** | The cloud's managed services. See [Cloud Resources](cloud-resources.md) |
| **Observability > Faults** | Problems with the Resource Group's resources |

Menu items stay greyed out until the Resource Group is ready. Items that live in a Kubernetes namespace also need a namespace.

## Dependencies

An Environment has no dependencies. Its Resource Groups each need a Cluster Baseline, and on a cloud, a Network Baseline.

{% hint style="warning" %}
Deprovision an Environment's Resource Groups before the Environment.
{% endhint %}

## What's next

Create a [Resource Group](resource-group.md) in the Environment, then add [Kubernetes Resources](kubernetes/README.md) and [Cloud Resources](cloud-resources.md) to it.

---
description: Logical partitions within the cluster for organizing and isolating workloads.
---

# Namespaces

A Namespace is a Kubernetes construct that provides a logical partition within a cluster. Namespaces are used to organize workloads, apply resource quotas, and separate teams or applications within the same cluster.

## Spec

| Field | Description |
|---|---|
| **Name** | The name of the Namespace |
| **Resource Group** | The Resource Group this Namespace belongs to |

## Result

The agent creates the namespace on the Resource Group's cluster through a ticket. Resources created in it inherit the Resource Group's identity and security boundaries. Namespaces start with delete protection on.

## Dependencies

A Namespace requires a **Resource Group**. Micro services, workloads, config maps, secrets, resource quotas, PVCs, Helm resources and ingresses are created inside Namespaces.

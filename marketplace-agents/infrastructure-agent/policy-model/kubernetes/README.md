---
description: >-
  Kubernetes resources managed inside a Resource Group: namespaces, node groups,
  micro services, workloads, configs, storage, Helm and ingresses.
---

# Kubernetes Resources

Once a Resource Group is ready, you can create and manage Kubernetes resources in it. They run on the Resource Group's cluster (EKS, AKS, OKE or a Kubernetes-only cluster) and inherit its access and network boundaries.

Open the Environment, pick the Resource Group, and use the **Micro Services** and **Kubernetes** menus:

| Menu | Resources |
| --- | --- |
| **Micro Services** | Containerized applications, as Deployments or StatefulSets, with optional autoscaling, a load balancer and ingress routes. See [Workloads](workloads.md) |
| **Kubernetes > Namespaces** | Namespaces. See [Namespaces](namespaces.md) |
| **Kubernetes > Nodes** | EKS node groups, AKS agent pools and OKE node pools. See [Node Groups](node-groups.md) |
| **Kubernetes > Workloads** | Jobs, CronJobs and DaemonSets. See [Workloads](workloads.md) |
| **Kubernetes > Configs** | Config Maps, Secrets and Resource Quotas. See [Configs and Secrets](configs-and-secrets.md) |
| **Kubernetes > Storage** | Persistent Volume Claims and Storage Classes. See [Storage](storage.md) |
| **Kubernetes > Helm** | Flux sources (Helm, OCI and Git repositories) and Helm Releases that install charts from them |
| **Kubernetes > Networks** | Ingresses |

Everything except namespaces, nodes and storage classes lives in a namespace, so create a namespace first. Namespaces and node groups are provisioned by the agent through a ticket. The other resources are applied to the cluster directly and are ready within seconds.

The cluster's own page, under **Infrastructure > Cluster**, shows everything running on the cluster, including resources created outside DuploCloud.

## Resource Types

<table data-view="cards"><thead><tr><th>Title</th><th>Description</th><th data-card-target data-type="content-ref">Target</th></tr></thead><tbody><tr><td><strong>Namespaces</strong></td><td>Logical partitions within the cluster for organizing and isolating workloads.</td><td><a href="namespaces.md">namespaces.md</a></td></tr><tr><td><strong>Node Groups</strong></td><td>Compute capacity for the cluster: EKS node groups, AKS agent pools and OKE node pools.</td><td><a href="node-groups.md">node-groups.md</a></td></tr><tr><td><strong>Workloads</strong></td><td>Micro services (Deployments and StatefulSets), Jobs, CronJobs and DaemonSets.</td><td><a href="workloads.md">workloads.md</a></td></tr><tr><td><strong>Configs and Secrets</strong></td><td>Config Maps, Secrets and Resource Quotas.</td><td><a href="configs-and-secrets.md">configs-and-secrets.md</a></td></tr><tr><td><strong>Storage</strong></td><td>Persistent Volume Claims and Storage Classes.</td><td><a href="storage.md">storage.md</a></td></tr></tbody></table>

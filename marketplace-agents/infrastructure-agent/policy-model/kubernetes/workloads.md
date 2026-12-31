---
description: >-
  Applications and jobs running in a Resource Group: micro services
  (Deployments and StatefulSets), Jobs, CronJobs and DaemonSets.
---

# Workloads

Workloads are the applications and jobs running on your cluster. Long-running applications are **Micro Services**. Jobs, scheduled jobs and per-node services are under **Kubernetes > Workloads**.

| Kind | Where | Used for |
| --- | --- | --- |
| **Deployment** | **Micro Services**, Workload Type **Deployment** | Stateless applications and services |
| **StatefulSet** | **Micro Services**, Workload Type **StatefulSet** | Applications that need stable identities and their own storage, such as databases and queues |
| **Job** | **Kubernetes > Workloads > Jobs** | A task that runs to completion |
| **CronJob** | **Kubernetes > Workloads > CronJobs** | A task that runs on a schedule |
| **DaemonSet** | **Kubernetes > Workloads > DaemonSets** | One pod per node, for log collectors and monitoring agents |

All workloads need a **Namespace**.

## Micro Services

A micro service is a containerized application with its Kubernetes service and, optionally, a load balancer. The form has these steps:

| Step | What you set |
|---|---|
| **Basics** | **Service Name**, **Namespace**, **Docker Image**, **Allocation Tag**, **Replication Type** and **Workload Type** (Deployment or StatefulSet). Optionally an autoscaler (HPA) and, for a StatefulSet, volume claim templates |
| **Pod Config** | Pod settings, including scheduling |
| **Environments** | Environment variables, and variables loaded from config maps and secrets |
| **Container Config** | Probes, volumes and other container settings |
| **Extra Containers** | Init containers and sidecar containers |
| **Load Balancer** | Container and service ports with their protocol, ingress routes, and ingress settings such as class, visibility, HTTP and HTTPS ports, timeout, health check, redirect and certificates |

For a walkthrough with screenshots, see [Step 5: Deploy Workloads](../../get-started-aws/provision-new/step-5-workloads.md).

## Jobs, CronJobs and DaemonSets

Each has its own list and create form under **Kubernetes > Workloads**. A CronJob also takes its schedule. These are applied to the cluster directly, without a provisioning ticket.

## Dependencies

Workloads require a **Resource Group** and a **Namespace**. A micro service with a load balancer on AWS uses the cluster's AWS Load Balancer Controller.

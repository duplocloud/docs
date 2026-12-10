---
description: See the cloud and Kubernetes resources discovered across the providers you have connected.
---

# Resources

The Resources section gives you a unified view of infrastructure resources managed across your cloud providers. From the left navigation sidebar, expand **Resources** to access provider sub-sections.

When a cloud **Provider** is configured, its resources are automatically discovered and displayed here. For example, DuploCloud AI Suite supports viewing AWS resources (EC2, RDS, S3, and more) and Kubernetes resources (Pods, Deployments, Services, and more).

---

## AWS Resources

Selecting **AWS** under Resources opens the AWS resource browser, displaying resources from the currently selected scope.

### EC2 Instances

The default view shows **EC2 Instances** — virtual machines running in your cloud environment. The table displays each instance's name, instance ID, type, state, availability zone, private IP address, public DNS name, VPC, and subnet.

![EC2 Instances overview](../../.gitbook/assets/resources-step-01-aws-ec2.png)

---

### Switching Scopes

The **Scope** selector at the top right of the page shows the current cloud account and tenant being viewed. Click it to open a dropdown listing all available scopes you have access to.

![Scope selector](../../.gitbook/assets/resources-step-02-scope-selector.png)

![Scope dropdown open](../../.gitbook/assets/resources-step-03-scope-open.png)

Select a different scope to view resources in that environment. The table immediately updates to show resources belonging to the selected scope.

![Scope selected](../../.gitbook/assets/resources-step-04-scope-sandbox.png)

---

### RDS Databases

Click the **RDS DBInstance** tab to view managed relational database instances. The table shows each database's name, role, engine type, endpoint, status, instance size, and parameter group.

![RDS DBInstance tab](../../.gitbook/assets/resources-step-05-aws-rds.png)

---

### S3 Buckets

Click the **S3 Bucket** tab to view object storage buckets. The table shows each bucket's name and ARN.

![S3 Bucket tab](../../.gitbook/assets/resources-step-06-aws-s3.png)

---

## Kubernetes Resources

Selecting **Kubernetes** under Resources opens the Kubernetes explorer for a cluster in the current workspace. If the workspace has no Kubernetes scope yet, the page says so and, if you can manage providers, links to **Manage Kubernetes providers**.

### Overview

The explorer opens on the cluster **Overview**:

* **Kubernetes** version, **Nodes** ready, **Pods** ready, **Restarts** and **Warnings** in the last hour.
* **Capacity** — CPU and memory requested and pod slots used, and the nodes grouped by instance type. These are the requests the scheduler has promised to pods, not live usage.
* **Needs attention** — pods that aren't ready, with their reason and restart count.
* **Recent warnings** — the latest warning events.

![Kubernetes explorer Overview](../../.gitbook/assets/resources-v100-step-01-k8s-overview.png)

### Choosing a cluster

Pick the cluster from the **Scope** list at the top of the explorer. It lists the workspace's Kubernetes scopes.

### Browsing resources

The sidebar groups resource types:

* **Cluster** — Overview, Nodes, Namespaces
* **Workloads** — Pods, Deployments, StatefulSets, DaemonSets, ReplicaSets, Jobs, CronJobs
* **Config** — ConfigMaps, Secrets, Resource quotas, Limit ranges, HPA, Disruption budgets, Service accounts
* **Network** — Services, Endpoints, Ingresses, Network policies
* **Storage**, **Access control** and **Observe** (events)

Click **«** at the top of the sidebar to collapse it.

Each list has a **Namespace** filter, a **Search** box, and quick filters for that type, each with its count; for Pods these are **Ready**, **Not ready** and **Completed**. Click the arrow on a pod row to see its containers and images.

![Pods list with a row expanded](../../.gitbook/assets/resources-v100-step-02-k8s-pods.png)

The list refreshes every 30 seconds while **Auto-refresh** is ticked. **Refresh** reloads it now.

### Details panel

Click a resource's name to open its details panel, with **Overview**, **Events** and **YAML** tabs. The YAML is read-only.

#### Secret values

For a Secret, the **Overview** tab has a **Data** section listing each key. Values are hidden and show only their size. Click **Reveal** to see a value, which is decoded in your browser only, then **Copy** to copy it or **Hide** to mask it again. The **YAML** tab hides the values too, unless you've revealed them.

![Secret details with hidden values](../../.gitbook/assets/resources-v100-step-03-k8s-secret.png)

### Actions and kubectl

The **⋮** menu on a row, or in the details panel, offers the actions for that type, for example logs, a shell, describe, scale, restart, cordon or delete. Actions that use kubectl open a tab at the bottom of the page with the command typed in; it runs only when you press **Enter**.

In the header:

* **kubectl** opens a terminal tab with `kubectl` access to the cluster.
* The download button saves a short-lived kubeconfig file for your own `kubectl`.

Read-only users can browse but don't get actions that change the cluster.

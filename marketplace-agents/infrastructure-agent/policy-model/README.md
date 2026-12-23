---
description: >-
  The building blocks of the Infrastructure Agent on every cloud: resources,
  their specs, results, and how they relate to each other.
---

# Policy Model

The Infrastructure Agent Policy Model defines the resources the agent manages and how they relate to each other. Understanding this model helps you understand what the agent can do and why the creation flow follows the order it does.

## The Resource Hierarchy

The Infrastructure Agent organizes infrastructure as a hierarchy. Each level depends on the one above it:

**Network Baseline → Cluster Baseline → Environment → Resource Group → Kubernetes and Cloud Resources**

<figure><picture><source srcset="../../../.gitbook/assets/policy-model-dark.png" media="(prefers-color-scheme: dark)"><img src="../../../.gitbook/assets/policy-model-light.png" alt="Infrastructure Agent policy model: resource hierarchy and dependency relationships"></picture><figcaption></figcaption></figure>

A **Network Baseline** is the networking foundation everything else runs on. A **Cluster Baseline** runs a managed Kubernetes cluster inside that network. An **Environment** is a logical grouping that holds one or more **Resource Groups**, and can reference shared **Plans**.

A **Resource Group** is the isolation boundary. Every resource created inside it inherits its boundaries. It holds two kinds of children:

* **Kubernetes resources**: namespaces, node groups, micro services, jobs, cron jobs, daemon sets, config maps, secrets, resource quotas, storage, Helm and Flux resources, and ingresses.
* **Cloud resources**: the managed services of the group's cloud, such as databases, storage, queues and virtual machines.

**Faults** surface issues across any resource at any level of the hierarchy.

## On each cloud

You choose the cloud account when you create a Network Baseline. Everything built on that network uses the same cloud.

| Resource | AWS | Azure | Oracle Cloud (OCI) |
| --- | --- | --- | --- |
| **Network Baseline** | VPC with subnets, NAT and route tables | VNet in its own resource group, with a network security group per subnet and NAT gateways | VCN with subnets, network security groups and gateways |
| **Cluster Baseline** | Amazon EKS | Azure Kubernetes Service (AKS) | Oracle Kubernetes Engine (OKE), with a default node pool |
| **Node groups** | EKS node groups | AKS agent pools | OKE node pools |
| **Resource Group** | IAM role and policies (including the account-wide `duplo-rg-common` policy), security groups, KMS key and EC2 key pair | Azure resource group with a managed identity that its resources use | Compartment |
| **Cloud resources** | Databases, storage, serverless, messaging, streaming and more. See [Cloud Resources](cloud-resources.md) | Virtual machines, storage accounts, PostgreSQL flexible servers, Managed Redis and Key Vaults | None yet |
| **Plan** | Hosted zone, ACM certificates, AMIs and KMS keys. The agent can look them up for you | Key Vault certificates, entered by hand | OCI certificates, entered by hand |
| **Provisioned with** | CloudFormation | ARM deployments | OCI Resource Manager (Terraform) |

You can also register a Kubernetes cluster you already run, on any cloud, as a **Kubernetes only** cluster. Its resource groups hold Kubernetes resources only.

Google Cloud (GCP) isn't supported yet.

## Resource Lifecycle

Every resource follows the same status lifecycle. Each resource shows its **Spec**, what was requested, and its result, what was provisioned. Resources that the agent provisions through a ticket link to that ticket. Updates trigger a reconciliation: the agent handles only the difference, not a full teardown and rebuild.

<details>

<summary>View all lifecycle states</summary>

| Status                | Description                                                |
| --------------------- | ---------------------------------------------------------- |
| **Pending**           | Resource has been created and is waiting to be provisioned |
| **Provisioning**      | The AI agent is actively provisioning the resource         |
| **Ready**             | Resource is live and available                             |
| **Failed**            | Provisioning or an update encountered an error             |
| **Blocked**           | Waiting for user input before proceeding                   |
| **Awaiting Approval** | A change is pending approval before it is applied          |
| **DeProvisioning**    | Resource is being torn down                                |
| **DeProvisioned**     | Resource has been removed                                  |
| **Deprovision Failed** | Teardown stopped on an error. Fix the cause and deprovision again |

</details>

## Resource Types

<table data-view="cards"><thead><tr><th>Title</th><th>Description</th><th data-card-target data-type="content-ref">Target</th></tr></thead><tbody><tr><td><strong>Network Baseline</strong></td><td>The networking foundation: a VPC, VNet or VCN.</td><td><a href="network-baseline.md">network-baseline.md</a></td></tr><tr><td><strong>Cluster Baseline</strong></td><td>A managed Kubernetes cluster (EKS, AKS or OKE) on top of a Network Baseline, or one you already run.</td><td><a href="cluster-baseline.md">cluster-baseline.md</a></td></tr><tr><td><strong>Environment</strong></td><td>A logical grouping of Resource Groups and Plans.</td><td><a href="environment.md">environment.md</a></td></tr><tr><td><strong>Resource Group</strong></td><td>The isolation boundary that holds Kubernetes and cloud resources.</td><td><a href="resource-group.md">resource-group.md</a></td></tr><tr><td><strong>Plan</strong></td><td>Shared references, such as a hosted zone, certificates and AMIs, for Environments.</td><td><a href="plan.md">plan.md</a></td></tr><tr><td><strong>Faults</strong></td><td>Issues detected across the hierarchy.</td><td><a href="faults.md">faults.md</a></td></tr><tr><td><strong>Kubernetes Resources</strong></td><td>Namespaces, node groups, workloads, configs, storage, Helm and ingresses inside a Resource Group.</td><td><a href="kubernetes/">kubernetes</a></td></tr><tr><td><strong>Cloud Resources</strong></td><td>The AWS and Azure services you can create in a Resource Group.</td><td><a href="cloud-resources.md">cloud-resources.md</a></td></tr><tr><td><strong>Databases</strong></td><td>AWS RDS, Aurora, DocumentDB and ElastiCache inside a Resource Group.</td><td><a href="databases/">databases</a></td></tr></tbody></table>

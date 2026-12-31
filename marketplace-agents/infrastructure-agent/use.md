---
description: >-
  Build a network, cluster and environment with the Infrastructure Agent, deploy
  into a resource group, follow and approve the agent's work, read Faults, and
  change the skills the agent uses.
---

# Use

You build infrastructure in a fixed order, because each resource sits on the one before it:

**Network → Cluster → Environment → Resource group → Kubernetes and cloud resources**

On AWS, a **Plan** can hold shared references, such as a hosted zone and certificates, for your environments. The [Policy Model](policy-model/README.md) describes every resource and its fields. For a full AWS walkthrough with screenshots, see [Provision New Infrastructure](get-started-aws/provision-new/README.md).

## Build a network

1. Open **Infrastructure > Network** and select **Create network**.
2. Enter a **Name**, pick the **Cloud** (AWS, Azure or Oracle Cloud), and pick the **Account (Scope)** to build in. Everything you build on this network uses that cloud account.
3. Select **Next**. Choose **Create new** to build a network, or **Import existing** to attach one you already run. An import creates nothing in your cloud.
4. Check the **Region**, enter the **VPC CIDR**, and pick the number of **Availability Zones** and the **NAT Gateway** option. For an import, give the **VPC ID**, or leave it blank and the agent lists the VPCs it finds.
5. Select **Create & Provision**, or **Create & Import** for an import.

The agent opens a ticket and provisions the network. See [Network Baseline](policy-model/network-baseline.md) for the fields on each cloud.

## Build a cluster

1. Open **Infrastructure > Cluster** and create a cluster.
2. Choose the **Mode**: **Create new**, or **Import existing** for a cluster you already run. Pick the **Cloud** and enter a **Name**, then select **Next**.
3. Pick the **Network** to build on. The cluster uses that network's cloud account, region and subnets.
4. Pick the **Cluster Type** (**Standard** or **Auto**), the **Version** and the other fields, and select **Create & Provision**.

When the cluster is ready, the agent installs its add-ons, such as Flux, external-dns and the cluster autoscaler, as the cluster's **Attributes**. It also creates a Kubernetes connection for the cluster, so it can manage what runs on it without more setup.

To use a cluster you already run, import it instead. On AWS you can import an existing EKS cluster. For any other cluster, choose **Kubernetes only** and pick a Kubernetes scope that's attached to your workspace. See [Cluster Baseline](policy-model/cluster-baseline.md).

The cluster's page shows a live view of what runs on it: pods, deployments, services, ingresses, volumes and events. Select **Download Kubeconfig** to use the cluster from your own machine.

## Create an environment and a resource group

1. Open **Infrastructure > Environments** and create an environment. Give it a **Name**, and optionally attach one or more [Plans](policy-model/plan.md).
2. Open the environment and select **Create Resource Group**. Pick the network and cluster it uses, and add any tags.

The resource group is where everything else lives. On AWS the agent creates its IAM role, security groups and KMS key. On Azure it creates a resource group with a managed identity, and on Oracle Cloud a compartment. See [Resource Group](policy-model/resource-group.md).

## Deploy into a resource group

Pick a resource group at the top of the environment's page. Its menu has four parts:

| Menu | What you create there |
| --- | --- |
| **Micro Services** | Containerized applications, with an optional load balancer. |
| **Kubernetes** | Namespaces, node groups, workloads (jobs, cron jobs, daemon sets), config maps, secrets, resource quotas, storage, Helm and Flux sources, and ingresses. |
| **Cloud Resources** | The managed services of the resource group's cloud, such as databases, buckets, queues and virtual machines. See [Cloud Resources](policy-model/cloud-resources.md). |
| **Observability > Faults** | Problems with this resource group's resources. |

The menu items stay greyed out until the resource group is ready. Items that live in a Kubernetes namespace also need a namespace first: create one under **Kubernetes > Namespaces**.

## Follow the agent's work

Every resource has a status. **Pending** means it's waiting to start, **Provisioning** that the agent is working, and **Ready** that it's done. The [Policy Model](policy-model/README.md#resource-lifecycle) lists every status.

Networks, clusters, cluster add-ons, resource groups, namespaces, node groups, RDS databases, ElastiCache and Azure virtual machines are provisioned through a ticket. Open the resource and follow the link to its ticket to watch each step. Other resources, such as queues, buckets and most Kubernetes resources, are created directly through the cloud or Kubernetes API, so they're ready within seconds.

Each resource page shows **Spec**, what you asked for, and the result the agent reported, such as IDs, endpoints and ARNs. To change a resource, edit it, if its type can be edited. The agent applies only the difference.

### When the agent needs you

- **Awaiting Approval:** the agent has a plan and waits for you before it changes anything. Open the ticket, read the plan, and approve or reject it. On a cluster, select **Review and Approve**. Replacing an ElastiCache cluster asks for approval. See [Tickets](../../armor/tickets.md).
- **Blocked:** the agent has a question. Answer it in the ticket.
- **Failed:** see the resource's faults and its ticket, fix the cause, then edit the resource and save it to try again. A cluster or a resource group has no edit option: deprovision it and create it again. See [Troubleshooting](troubleshooting.md).

## Read Faults

**Infrastructure > Faults** lists problems across every resource in the workspace. An environment's **Observability > Faults** shows only its resource group's. Faults come from:

- A provisioning run that failed, with the agent's explanation.
- Unhealthy workloads, such as a pod in `CrashLoopBackOff` or `ImagePullBackOff`.
- CloudFormation drift checks on AWS.

Select **View details** to see the severity, the message and details such as pod logs, with a link to the ticket if there is one. See [Faults](policy-model/faults.md).

## Ask the agent

Most resource pages have **Ask the Agent**. It opens a ticket about that resource, so you can ask why something failed, what a setting does, or what it would take to change it. The agent works with the resource's cloud account and the workspace's other scopes.

## Deprovision

Select **Deprovision** on a resource to delete it from your cloud. Deprovision a resource group to delete it with everything inside it. Dependants come first: you can't deprovision a network while a cluster uses it, or a cluster while an environment uses it. See [Permissions and Safety](permissions-and-safety.md#what-it-deletes) for the safeguards.

## Change the agent's skills

The agent provisions networks, clusters, cluster add-ons, resource groups, plans, namespaces, node groups, RDS, ElastiCache and Azure virtual machines with built-in skills. To enforce your own standards, such as a tagging policy, CIDR conventions or compliance checks, an administrator can map one of these to your own skill.

| Resource | Sub types | Default skill |
| --- | --- | --- |
| `Network`, `Cluster`, `ResourceGroup`, `ClusterAttributes` | `aws-…`, `azure-…`, `oci-…` | `duplo-aws-infra`, `duplo-azure-infra` or `duplo-oci-infra` |
| `Plan` | `aws-plan` | `duplo-aws-infra` |
| `ClusterAttributes` (Kubernetes-only clusters), `Namespace`, `AWSEksNodeGroup` | `k8s_only-cluster-attributes`, `kubernetes-namespace`, `aws-eks-nodegroup` | `duplo-kubernetes-infra` |
| `AWSRdsInstance`, `AWSRdsCluster`, `AWSElastiCache` | `aws-rds-instance`, `aws-rds-cluster`, `aws-elasticache` | `duplo-aws-resources` |
| `AzureVirtualMachine` | `azure-virtual-machine` | `duplo-azure-resources` |

For example, the sub type for an AWS network is `aws-network-baseline`, and for an Azure cluster `azure-cluster-baseline`.

### Example: enforce a tagging policy

{% stepper %}
{% step %}
### Write your skill

Copy `duplo-aws-infra` and add your tagging rules to its network and cluster sections. See [Creating a Skill](../../armor/skills/README.md#creating-a-skill).
{% endstep %}

{% step %}
### Map it

Go to **Administration > Settings > Skills > Skill Mapping**, select **Add Override**, and map `Network` / `aws-network-baseline` and `Cluster` / `aws-cluster-baseline` to your skill.
{% endstep %}

{% step %}
### Check it

Create a network. Its ticket loads your skill instead of the default.
{% endstep %}
{% endstepper %}

{% hint style="warning" %}
An override applies to every workspace, and to existing tickets of that type as well as new ones. Test your skill first. See [Platform Skills and Overrides](../../armor/skills/platform-skills-and-overrides.md).
{% endhint %}

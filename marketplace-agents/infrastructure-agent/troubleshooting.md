---
description: >-
  Common problems with the Infrastructure Agent, the messages you may see, and
  how to fix them.
---

# Troubleshooting and FAQ

Start with the resource's faults: open the resource, or **Infrastructure > Faults**, and select **View details**. Then open the resource's ticket to see the step that failed.

## Common problems

| What you see | What it means | What to do |
| --- | --- | --- |
| **Infrastructure** isn't in the left menu | The agent isn't activated, or the platform is older than 1.1.0. | Activate it in **Marketplace > Agent Marketplace**. See [Set Up](set-up.md). |
| The **Account (Scope)** list is empty | The workspace has no cloud scope. | Add the cloud account as a provider and attach a scope to the workspace. See [Connect a cloud account](set-up.md#connect-a-cloud-account). |
| A resource stays **Failed** | The agent hit an error it couldn't get past, often a missing permission or a cloud quota. | Read the fault and the ticket. Fix the cause, then edit the resource and save it to try again. A cluster or a resource group has no edit option: deprovision it and create it again. |
| A new AWS cluster is **Ready**, but its **Attributes** are empty and resource groups don't list it | The cloud account connects with access keys. The agent sets up the cluster's Kubernetes connection and add-ons only when the account connects with an IAM role. | Connect the AWS account with an IAM role before you create the cluster. See [Connect a cloud account](set-up.md#connect-a-cloud-account). |
| A node group on an EKS Auto Mode cluster stays **Provisioning**, and its nodes are `NotReady` | Auto Mode clusters don't include the networking add-ons that node groups need. | Add the `vpc-cni` and `kube-proxy` EKS add-ons in AWS (the EKS console or `aws eks create-addon`). The cluster's **Attributes** page skips them. |
| A resource stays **Provisioning** | The ticket is still running, or it stopped. | Open the ticket. A run that goes past its time limit shows as a fault. |
| **Awaiting Approval** | The agent waits for you before it changes anything. | Open the ticket and approve or reject the plan. |
| **Blocked** | The agent has a question. | Answer it in the ticket. |
| A menu item in an environment is greyed out with **Resource group has not been provisioned yet** | The resource group isn't ready. | Wait until its status is **Ready**, or check its faults. |
| A menu item is greyed out with **No namespace available — create one first** | The resource lives in a Kubernetes namespace. | Create a namespace under **Kubernetes > Namespaces**. |
| **Cannot deprovision Network: one or more Clusters still use it.** | Something still depends on the network. | Deprovision the clusters, or resource groups, that use it first. |
| **Deprovision** is greyed out on a resource group or namespace | Delete protection is on. | Turn delete protection off on the resource, then deprovision it. |
| **Kubernetes-only clusters register an existing cluster and cannot be deprovisioned** | The cluster wasn't built by the agent. | Delete the registration instead. Nothing in the cluster changes. |
| A database in an imported AWS network fails to provision | The imported network has no RDS or ElastiCache subnet group. | Create the subnet groups in your VPC, or pick one in the database's **DB Subnet Group** field. |
| A pod fault such as `CrashLoopBackOff` or `ImagePullBackOff` | A workload is unhealthy. | Open **View details** for the pod's logs. Check the image name and tag, and the workload's environment variables and secrets. |

## FAQ

**Which clouds are supported?** AWS, Azure and Oracle Cloud, plus clusters you already run (Kubernetes only). Google Cloud isn't supported yet. See [Supported clouds](README.md#supported-clouds).

**Can I use infrastructure I already have?** Yes. Import a network, import an EKS cluster, or register any Kubernetes cluster as **Kubernetes only**. You can also ask the agent about any resource the cloud account can see. See [Connect to Existing Infrastructure](get-started-aws/connect-existing/README.md).

**Does deprovisioning an imported network delete it?** No. It only removes DuploCloud's record. See [What it deletes](permissions-and-safety.md#what-it-deletes).

**Can I change how the agent provisions?** Yes. Map a resource type to your own skill. See [Change the agent's skills](use.md#change-the-agents-skills).

**I used DevOps in the left menu before. Where did it go?** From version 2.0.0, the same pages are under **Infrastructure**, and your old links still work.

**What's the difference from the Terraform Agent?** See [Infrastructure Agent or Terraform Agent?](README.md#infrastructure-agent-or-terraform-agent)

---
description: >-
  Create a Plan — a region-scoped catalog of the hosted zone, ACM certificates,
  and AMIs your environments build from.
---

# Step 3: Create a Plan

A Plan records the AWS account-level resources your environments and workloads will reference: a Route 53 hosted zone for DNS, ACM certificates for TLS, and AMIs for compute. Creating a Plan before the Environment means you can attach it when you create the Environment.

Unlike the Network and Cluster, a Plan provisions nothing in AWS. It is a catalog record that points at resources that already exist in your account, and it is **Ready** as soon as you create it.

## What gets created

* A Plan record tagged with an AWS region, optionally inherited from a Network Baseline
* References to a primary Route 53 hosted zone, ACM certificates, and AMIs, entered by hand or picked with the agent's help
* Nothing in AWS. Deleting the Plan removes only the record; the hosted zones, certificates, and AMIs it references are not affected.

## How Plans are used

When a Plan is attached to an Environment, resources in that Environment draw on it:

* **Certificates** appear in the certificate picker when you add a Kubernetes ingress, filtered to the network's region
* **The primary hosted zone** is suggested as the host domain for ingress routing rules
* **AMIs** are offered when you provision hosts
* **KMS keys** registered on the Plan can be used to encrypt resources

An Environment can attach more than one Plan. A Plan can't be deleted while an Environment still references it.

## Walkthrough

### Step 1 — Navigate to Plans

In the left sidebar, open **Infrastructure** and select **Plans**.

![](../../../../.gitbook/assets/plan-step-01.png)

### Step 2 — Plans List

The **Plans** page lists every plan in the workspace with its region, hosted zone, certificate count, AMI count, and description. Summary cards above the table show the total number of plans and how many are ready, in progress, or need attention. Click **Create plan** to begin.

![](../../../../.gitbook/assets/plan-step-02.png)

### Step 3 — Plan Details

The **Create Plan** wizard opens. Fill in the first page:

* **Name** — a unique identifier (e.g. `prod-plan`). Starts with a letter; letters, numbers, hyphens and underscores.
* **Description** — optional
* **Region source** — optional. Choose **Pick a region directly** to select an AWS region, or **Inherit from a Network Baseline** to take the region from a network you've already provisioned. Leave it blank for a region-agnostic Plan.
* **Network Baseline** — shown when you inherit the region. Select the network from Step 1; only completed networks are listed. The resolved region appears below the field.
* **Metadata** — optional key/value pairs

The region and Network Baseline can't be changed after the Plan is created.

Click **Next**.

![](../../../../.gitbook/assets/plan-step-03.png)

### Step 4 — References

The **References** page collects the resources the Plan points at. Every field is optional:

* **Primary hosted zone** — the Route 53 hosted zone ID and domain name
* **Certificates** — ACM certificate ARNs and their domains
* **KeyVault Certificates** — for Azure Application Gateway ingress; leave empty for AWS
* **OCI Certificates** — for Oracle Cloud ingresses; leave empty for AWS
* **AMIs** — AMI IDs, with an optional name and description

Fill in whatever you already know. You can leave everything blank and have the agent look up and select values from your AWS account after the Plan is created.

Click **Create Plan**.

![](../../../../.gitbook/assets/plan-step-04.png)

### Step 5 — Plan Detail Page

DuploCloud creates the Plan and opens its detail page with the status **Ready**. The **Spec** tab shows the region, linked Network Baseline, hosted zone and scope. The **KMS Keys** tab is where you register customer-managed KMS keys by hand, and **Metadata** holds the Plan's key/value pairs. The **Resources** panel on the right counts the Plan's certificates and AMIs.

Click **Ask the Agent** to populate the references from your AWS account.

![](../../../../.gitbook/assets/plan-step-05.png)

### Step 6 — Choose a Scope

The first time you ask the agent about a Plan, a modal asks for a cloud **Scope** that gives the agent access to your AWS account (e.g. `full-access-us-east-1`). The scope is saved on the Plan and reused for every later agent session.

Click **Start LLM session**. DuploCloud opens an agent ticket for the Plan and takes you to it.

![](../../../../.gitbook/assets/plan-step-06.png)

### Step 7 — Answer the Agent's Questions

The ticket opens with the request to configure the Plan, and the agent asks what it needs to know: which Plan, which references to set up, and whether you have the values or want it to look them up. Answer each question and click **Next**, then **Submit answers**.

To choose from what's in your account, ask the agent to list the hosted zones and issued certificates and let you pick. The questions can differ from run to run.

![](../../../../.gitbook/assets/plan-step-07.png)

### Step 8 — Pick the Hosted Zone and Certificates

The agent looks up your public Route 53 hosted zones and issued ACM certificates in the Plan's region, and shows them as lists. Select the ones to use, click **Next** to move from hosted zones to certificates, and click **Submit answers**.

For AMIs, the agent asks for a filter first (by name, by tag, or the latest), because an account can hold hundreds of them.

![](../../../../.gitbook/assets/plan-step-08.png)

### Step 9 — Plan Updated

The agent reads the current Plan, adds your picks and confirms the result:

* **Primary hosted zone** — replaced by your pick
* **Certificates** and **AMIs** — your picks are added to any already on the Plan, without duplicates

The agent only reads from AWS. It doesn't create, change, or delete any AWS resource, and it writes only to the Plan. You can ask the agent again at any time, or edit the Plan directly.

![](../../../../.gitbook/assets/plan-step-09.png)

{% hint style="info" %}
If the agent says it was refused access to the Plan, reply **Use the duplo-aws-infra skill to add my selections to this plan.** Your picks aren't lost.
{% endhint %}

### Step 10 — Review the Result

Back on the Plan detail page, the **Result** view shows what the Plan now references, with tabs for **Primary hosted zone**, **Certificates**, **AMIs**, **OCI Certificates** and **KeyVault Certificates**. Switch between **Spec** and **Result** at the top right. The **Resources** panel shows the updated counts.

![](../../../../.gitbook/assets/plan-step-10.png)

## Next step

Once the Plan is ready, proceed to [Step 4: Create an Environment](step-4-environment.md).

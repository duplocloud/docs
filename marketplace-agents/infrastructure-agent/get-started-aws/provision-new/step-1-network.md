---
description: >-
  Create a Network Baseline — a VPC with public and private subnets across
  multiple availability zones.
---

# Step 1: Create a Network

A Network Baseline provisions the VPC that all other resources will run inside. This is the first resource you create.

## What gets created

* A VPC with your chosen CIDR block
* Public and private subnets, one pair per availability zone
* An Internet Gateway for public subnet routing
* NAT Gateways for private subnet outbound access (if enabled)
* Route tables for public and private subnets
* RDS and ElastiCache subnet groups pre-configured for databases
* An all-host security group for the network, created with no inbound rules
* A VPC peering connection to the helpdesk VPC, with routes and an inbound HTTPS rule (if **Peer with helpdesk VPC** is enabled)

## Walkthrough

### Step 1 — Navigate to Network

In the left sidebar, open **Infrastructure** and select **Network**.

![](../../../../.gitbook/assets/network-step-01.png)

### Step 2 — Network List

The **Networks** page lists every network in the workspace, with summary cards for total, ready, in-progress and needs-attention networks. Use the **AWS**, **Azure** and **GCP** filters to narrow the list. Click **Create network** to begin.

![](../../../../.gitbook/assets/network-step-02.png)

### Step 3 — Network Details

The **Create Network Baseline** wizard opens. Fill in the first page:

* **Name** — a unique identifier for the network (e.g. `prod-vpc-us-east-1`). Letters, numbers and hyphens.
* **Cloud** — select **AWS**
* **Description** — optional
* **Account (Scope)** — the cloud account scope to provision into
* **Metadata** — optional key/value pairs to attach to the network

Click **Next**.

![](../../../../.gitbook/assets/network-step-03.png)

### Step 4 — Network Spec

Define the network configuration. Select **Create new** to provision a fresh VPC, or **Import existing** to register an existing one.

* **Region** — the AWS region (e.g. `us-east-1 — N. Virginia`)
* **VPC CIDR** — the IP range for the VPC (e.g. `10.0.0.0/16`). The platform checks for overlap with existing networks.
* **Availability Zones** — number of AZs to span (`2` or `3`)
* **NAT Gateway** — `One per AZ (High Availability)`, `Single NAT Gateway` (the default), or `None`
* **Customize subnet CIDRs** — off by default. Turn it on to enter your own public and private CIDR for each AZ instead of having them computed. Each CIDR must sit inside the VPC CIDR and not overlap the others.
* **Subnet Prefix** — the prefix length of each subnet (e.g. `24`); must be at least the VPC prefix + 3. Hidden when **Customize subnet CIDRs** is on.
* **Peer with helpdesk VPC** — on by default. Peers the new VPC with the DuploCloud helpdesk VPC so that instances and databases in private subnets are reachable from DuploCloud. When enabled, the VPC CIDR must not overlap the helpdesk VPC or any other network already peered with it.

The **Subnets — computed from CIDR** table previews the private and public subnet CIDRs that will be created per AZ before you submit.

Click **Create & Provision**.

![](../../../../.gitbook/assets/network-step-04.png)

### Step 5 — Network Detail Page

DuploCloud creates the network and opens its detail page. The header shows the account, region and cloud, and the **Provisioning** panel on the right tracks the network's status. Provisioning runs as an agent ticket: click **Track Status** (or **Ask the Agent** in the header) to open it.

![](../../../../.gitbook/assets/network-step-05.png)

### Step 6 — Agent Ticket Opens

The ticket starts with the request DuploCloud sent: provision the network with the `duplo-aws-infra` skill, using the configuration from your form. The agent reads the skill and the configuration, then checks the region, the availability zones and the address range. It also confirms that no stack for this network exists yet and that no other VPC in the region uses the same CIDR.

Expand **I ran the following commands** to see exactly what the agent ran.

![](../../../../.gitbook/assets/network-step-06.png)

### Step 7 — Stack Created

The agent works out the subnet ranges and deploys a CloudFormation stack with the VPC, subnets, internet gateway, NAT gateway, route tables and subnet groups. This usually takes a few minutes. When the stack reaches `CREATE_COMPLETE`, the agent reads its outputs and looks up the details CloudFormation doesn't return, such as available IPs and route table associations.

When helpdesk VPC peering is on, the stack also creates the peering request, this VPC's routes to the helpdesk VPC and an inbound HTTPS rule. DuploCloud then accepts the connection and adds the matching routes on the helpdesk side. If the agent can't find a helpdesk VPC, it skips peering, records a warning and provisions everything else.

![](../../../../.gitbook/assets/network-step-07.png)

### Step 8 — Provisioning Complete

The agent saves the results to the network, marks it **Complete**, and lists what it created: the VPC, the public and private subnets, the NAT gateway, the route tables, the security group and the subnet groups. The exact wording differs from run to run.

![](../../../../.gitbook/assets/network-step-08.png)

## Next step

Once the network's status shows **Ready**, proceed to [Step 2: Create a Cluster](step-2-cluster.md).

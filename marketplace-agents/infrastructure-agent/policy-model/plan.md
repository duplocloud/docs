---
description: >-
  Shared references, such as a hosted zone, certificates, AMIs and KMS keys,
  that Environments and their resources use.
---

# Plan

A Plan holds references to things that already exist in your cloud account and that several Environments share: a primary DNS hosted zone, TLS certificates, AMIs and KMS keys. Instead of looking them up for every resource, you record them once in a Plan and attach the Plan to any Environment that needs them. A single Plan can be attached to many Environments.

A Plan provisions nothing. It's a set of references, and it's ready as soon as you save it.

## Spec

| Field | Description |
|---|---|
| **Name** and **Description** | What the Plan is for |
| **Region source** | Optional. A provisioned Network Baseline, or an AWS region. Leave it blank for a Plan that works in any region. The region can only be set when you create the Plan |
| **Primary hosted zone** | The Route 53 hosted zone ID and domain name used for DNS |
| **Certificates** | ACM certificates, by ARN and domain. Azure Key Vault certificates and OCI certificates can be entered here too |
| **AMIs** | AMI IDs with a friendly name and description |
| **KMS Keys** | Added from the Plan's page: a key name, key ID and ARN |

## Let the agent fill it in (AWS)

On AWS, attach a cloud scope to the Plan, and the agent opens a ticket that lists the hosted zones, certificates and AMIs in that account and region. Pick the ones you want and the agent writes them into the Plan. You can also select **Ask the Agent** on the Plan's page at any time.

## Dependencies

A Plan can reference a **Network Baseline** for its region and account. **Environments** reference Plans: their workloads and load balancers use the Plan's hosted zone and certificates for DNS and TLS.

## What's next

Attach the Plan when you create an [Environment](environment.md). For a walkthrough, see [Step 3: Create a Plan](../get-started-aws/provision-new/step-3-plan.md).

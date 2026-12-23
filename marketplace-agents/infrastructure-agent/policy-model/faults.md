---
description: >-
  Cross-resource issues detected across the Infrastructure Agent hierarchy — surfaced
  with severity, context, and links to the originating ticket.
---

# Faults

Faults are issues detected by the platform across any resource in the Infrastructure Agent: networks, clusters, resource groups, workloads or databases. They're surfaced centrally so teams can see and act on problems without hunting through individual resource views.

Faults come from:

* **Provisioning runs.** When the agent's ticket fails, the agent records what went wrong. A run that goes past its time limit is a fault too.
* **Kubernetes health checks.** Unhealthy workloads, such as a pod in `CrashLoopBackOff` or `ImagePullBackOff`, with the pod's logs.
* **Drift checks on AWS.** The platform checks the CloudFormation stacks it manages for drift, at most every 30 minutes per stack.
* **Deprovisioning.** A cluster or resource group whose teardown couldn't remove a child resource.

Each Fault captures what went wrong, how severe it is, which resource is affected, and when it was detected. Where the fault originated from a ticket execution, a direct link to that ticket is included.

## Severity Levels

| Severity | Description |
|---|---|
| **Info** | Informational — no immediate action required |
| **Warning** | Something is degraded or suboptimal, but the resource is still functional |
| **Error** | The resource has encountered a problem that requires attention |
| **Critical** | A severe issue that may be causing an outage or data loss |

## Fault Details

Each Fault includes:

| Field | Description |
|---|---|
| **Message** | A description of the issue |
| **Severity** | Info, Warning, Error, or Critical |
| **Resource** | The resource type, ID, and name the fault is attached to |
| **Detected At** | When the fault was first detected |
| **Details** | Additional context or diagnostic information |
| **Ticket** | A link to the ticket that triggered or detected this fault, if applicable |

## Where Faults Appear

**Infrastructure > Faults** lists the faults across all resources in the workspace, most severe first. In an Environment, **Observability > Faults** shows the faults of the selected Resource Group, and resource pages show their own faults. Select **View details** on a fault to read it in full, or open the affected resource.

## What's next

Return to the [Policy Model overview](README.md) to explore the full resource hierarchy.

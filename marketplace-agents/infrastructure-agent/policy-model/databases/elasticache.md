---
description: Amazon ElastiCache clusters (Redis, Valkey and Memcached) inside a Resource Group.
---

# ElastiCache

Amazon ElastiCache provides managed in-memory data stores for caching and session management. The Infrastructure Agent provisions ElastiCache clusters inside a Resource Group, through a ticket.

## Spec

| Field | Description |
|---|---|
| **Engine** | **Redis**, **Valkey** or **Memcached** |
| **Engine Version** | The ElastiCache engine version |
| **Node Type** | The compute and memory capacity (e.g. `cache.t3.micro`) |
| **Number of Nodes** | Number of cache nodes |
| **Multi-AZ** | Enable automatic failover across AZs (Redis and Valkey) |
| **Encryption at Rest** | Encrypt data stored on disk (Redis and Valkey) |
| **Encryption in Transit** | Require TLS for all connections |

## Result

| Field | Description |
|---|---|
| **Endpoint** | The connection endpoint for your application |
| **Port** | The port the cluster is listening on |

## Dependencies

ElastiCache requires a **Resource Group**. The Environment's Network Baseline must have the ElastiCache private subnet group available (created automatically during network provisioning). ElastiCache is provisioned into private subnets only.

{% hint style="warning" %}
A change that needs the cluster replaced, such as a new engine, waits for your approval in the ticket before the agent replaces it.
{% endhint %}

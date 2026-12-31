---
description: >-
  The AWS and Azure services the Infrastructure Agent creates and manages inside
  a Resource Group.
---

# Cloud Resources

Cloud resources are the managed services of a Resource Group's cloud. Each is created inside a [Resource Group](resource-group.md) and inherits its identity, network rules, encryption key and tags.

Open the Environment, pick the Resource Group, and open **Cloud Resources**. The menu shows the services of the group's cloud. Oracle Cloud (OCI) has no cloud resources yet.

RDS, ElastiCache and Azure virtual machines are provisioned by the agent through a ticket. The other services are created directly through the cloud's API and are ready within seconds. You can still ask the agent about any of them with **Ask the Agent**.

## AWS

| Menu | Service | Description |
| --- | --- | --- |
| **Hosts** | EC2 | Virtual machines, reached through SSM Session Manager, or SSH if the Resource Group allows it |
| **KMS Keys** | AWS KMS | The Resource Group's encryption keys |
| **Serverless > AWS Lambda** | Lambda | Serverless functions |
| **Storage > AWS S3** | S3 | Object storage buckets |
| **Storage > EFS** | EFS | Shared file storage for hosts and containers |
| **Storage > ECR** | ECR | Private container image registries |
| **Databases > RDS** | RDS | Database instances, and Aurora and DocumentDB clusters. See [RDS](databases/rds.md) |
| **Databases > ElastiCache** | ElastiCache | Redis, Valkey and Memcached. See [ElastiCache](databases/elasticache.md) |
| **Analytics > Kafka** | Amazon MSK | Managed Apache Kafka |
| **Messaging > Amazon MQ** | Amazon MQ | ActiveMQ and RabbitMQ brokers, and their configurations |
| **Messaging > EventBridge Rules** | EventBridge | Event rules |
| **Networks > Security Group Rules** | EC2 security groups | Ingress rules on the Resource Group's security groups |
| **Access Grants** | S3 Access Grants | Grants that give identities access to S3 locations |
| **App Integration > SQS Queues** | SQS | Message queues |
| **App Integration > AWS Secrets** | Secrets Manager | Secrets for your applications |
| **App Integration > SNS Topics** | SNS | Pub/sub topics |
| **App Integration > SSM Parameters** | SSM Parameter Store | Configuration parameters |

## Azure

| Menu | Service | Description |
| --- | --- | --- |
| **Hosts > Azure VM** | Azure Virtual Machines | Virtual machines, with a network interface and an optional public IP |
| **Storage > Storage Accounts** | Azure Storage | Storage accounts, with private endpoints on the account's page |
| **Databases > PostgreSQL Flexible Servers** | Azure Database for PostgreSQL | PostgreSQL flexible servers |
| **Databases > Managed Redis** | Azure Managed Redis | In-memory data stores, with private endpoints on the cache's page |
| **Security > Key Vaults** | Azure Key Vault | Key vaults for secrets, keys and certificates |

## Dependencies

Cloud resources require a **Resource Group** on a cloud (not Kubernetes-only). Deprovisioning a resource deletes it from your cloud. See [Permissions and Safety](../permissions-and-safety.md#what-it-deletes).

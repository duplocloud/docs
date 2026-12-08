---
description: The AWS services the Infrastructure Agent can provision and manage.
---

# AWS Services

The Infrastructure Agent provisions and manages these AWS services. Each is created inside a [Resource Group](policy-model/resource-group.md) and inherits its boundaries and tags. Ask the agent in a ticket, or open the Resource Group in the portal.

## Compute and Containers

| Service | Description |
| --- | --- |
| Kubernetes on EKS | Workloads, jobs, ingress, config and storage on the Environment's cluster. See [Kubernetes Resources](policy-model/kubernetes/README.md) |
| EKS node groups | See [Node Groups](policy-model/kubernetes/node-groups.md) |
| EC2 hosts | Virtual machines, reached by SSM or SSH as the Resource Group allows |
| Lambda | Serverless functions |
| App Runner | Managed container applications |
| ECR | Private container image registry |

## Storage

| Service | Description |
| --- | --- |
| S3 | Object storage buckets |
| EFS | Shared file storage for hosts and containers |

## Databases

| Service | Description |
| --- | --- |
| RDS | Database instances and Aurora clusters. See [RDS](policy-model/databases/rds.md) |
| ElastiCache | In-memory data stores. See [ElastiCache](policy-model/databases/elasticache.md) |

## Messaging and Streaming

| Service | Description |
| --- | --- |
| SNS | Pub/sub topics |
| SQS | Message queues |
| Amazon MSK | Managed Apache Kafka |
| Amazon MQ | ActiveMQ and RabbitMQ brokers, including their configuration revisions |
| EventBridge | Event rules |

## Security and Configuration

| Service | Description |
| --- | --- |
| Secrets Manager | Secrets for your applications |
| SSM Parameter Store | Configuration parameters |
| Security group rules | Ingress rules on the Resource Group's security groups |

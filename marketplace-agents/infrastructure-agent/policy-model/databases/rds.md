---
description: Amazon RDS instances and clusters, including Aurora and DocumentDB, inside a Resource Group.
---

# RDS

Amazon RDS provides managed relational databases. The Infrastructure Agent provisions single RDS instances and multi-node clusters (Aurora or DocumentDB) inside a Resource Group, through a ticket.

## Spec

{% tabs %}
{% tab title="RDS Instance" %}
A single database instance. Suitable for MySQL, PostgreSQL, MariaDB, SQL Server, Oracle, and non-Aurora deployments.

| Field | Description |
|---|---|
| **Engine** | Database engine: MySQL, PostgreSQL, MariaDB, SQL Server, Oracle, Aurora MySQL, Aurora PostgreSQL |
| **Engine Version** | The database engine version |
| **Instance Class** | The compute and memory capacity (e.g. `db.t3.medium`) |
| **Storage** | Allocated storage size in GB and type (gp2, gp3, io1, io2) |
| **Provisioned IOPS** | Required for io1 and io2 storage. Optional for gp3, which applies a 3,000 IOPS baseline when omitted |
| **Performance Insights** | Enable query-level performance monitoring for the instance. Disabled by default |
| **DB Subnet Group** | Optional. Select an existing subnet group or enter a name. Leave blank to use the network's managed subnet group |
| **Multi-AZ** | Deploy a standby replica in a different AZ for high availability |
| **Database Name** | The initial database name |
| **Username** | The master username |
| **Backup Retention** | Number of days to retain automated backups (0 to disable) |
| **Encryption** | Enable encryption at rest using the Resource Group's KMS key |
{% endtab %}

{% tab title="RDS Cluster" %}
A cluster of one to four instances, with a writer endpoint and reader endpoints. The engine is Aurora MySQL, Aurora PostgreSQL or DocumentDB.

| Field | Description |
|---|---|
| **Engine** | Aurora MySQL, Aurora PostgreSQL or DocumentDB |
| **Engine Version** | The engine version |
| **Instance Class** | The instance class for cluster nodes |
| **Number of Instances** | Total number of instances (writer + readers) |
| **Database Name** | The initial database name |
| **Backup Retention** | Days to retain automated backups |
| **Encryption** | Enable encryption at rest |
{% endtab %}
{% endtabs %}

## Dependencies

RDS resources require a **Resource Group**. The Environment's Network Baseline provides RDS subnet groups, created automatically during network provisioning and selected based on the instance's visibility. A specific subnet group can be chosen instead using the optional **DB Subnet Group** field.

---
description: Managed AWS databases inside a Resource Group, such as RDS, Aurora, DocumentDB and ElastiCache.
---

# Databases

The Infrastructure Agent provisions managed databases inside a Resource Group, under **Cloud Resources > Databases**. This section covers the AWS databases. On Azure, it also creates Azure Database for PostgreSQL flexible servers and Azure Managed Redis; see [Cloud Resources](../cloud-resources.md).

On AWS, databases are provisioned into the private subnets of the Environment's Network Baseline, using the subnet groups created during network provisioning.

## Database Types

<table data-view="cards">
  <thead>
    <tr>
      <th>Title</th>
      <th>Description</th>
      <th data-card-target data-type="content-ref">Target</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>RDS</strong></td>
      <td>Amazon RDS instances (MySQL, PostgreSQL, MariaDB, SQL Server, Oracle) and clusters (Aurora MySQL, Aurora PostgreSQL, DocumentDB).</td>
      <td><a href="rds.md">RDS</a></td>
    </tr>
    <tr>
      <td><strong>ElastiCache</strong></td>
      <td>Amazon ElastiCache: Redis, Valkey and Memcached in-memory data stores.</td>
      <td><a href="elasticache.md">ElastiCache</a></td>
    </tr>
  </tbody>
</table>

## Dependencies

All databases require a **Resource Group** whose **Network Baseline** has RDS and ElastiCache subnet groups available.

{% hint style="warning" %}
Subnet groups are created automatically during Network Baseline provisioning. Networks attached using **Import** mode may not have subnet groups — provisioning a database into an imported network without them will fail.
{% endhint %}

---
description: Connect an AWS account with an IAM role or an access key so agents can query and manage its resources.
---

# Amazon Web Services (AWS)

The AWS Cloud Provider lets DuploCloud AI agents interact with your AWS account — querying resources, running CLI commands, and managing infrastructure on your behalf. There are two ways to authenticate: using an **IAM Role** (recommended) or using an **Access Key**.

> Use this [CloudFormation Template](https://us-west-2.console.aws.amazon.com/cloudformation/home?region=us-west-2#/stacks/create/review?templateURL=https://duploservices-ai-access-227120241369.s3.us-west-2.amazonaws.com/aws.yaml) to easily create the AWS and Kubernetes Credentials you can use to connect with DuploCloud. You can also [Download the CloudFormation Template](https://duploservices-ai-access-227120241369.s3.us-west-2.amazonaws.com/aws.yaml) for review. For more information, refer to [this public git repo](https://github.com/duplocloud/duplocloud-helpdesk-access).

***

## Setting Up IAM Access with CloudFormation (Recommended)

Before adding credentials, you need an IAM role in your AWS account that HelpDesk can assume. The easiest way is the **DuploCloud Access CloudFormation template** — it takes 2–3 minutes and outputs Role ARNs you can use directly.

### Prerequisites (EKS)

If you plan to enable either EKS role (`EnableEKSAdmin` or `EnableEKSReadOnly`), you must first enable **EKS API access** on the target cluster. The template creates Kubernetes access using `AWS::EKS::AccessEntry`, which only works when the cluster's authentication mode includes the EKS API — either `API` or `API_AND_CONFIG_MAP`. Clusters in `CONFIG_MAP`-only mode will fail to deploy.

**Complete this before launching the CloudFormation template.**

**Via the AWS Console:**

1. In the AWS Console, search for **EKS**.
2. Select your cluster.
3. Click the **Access** tab.
4. Under **Access configuration**, click **Manage**.
5. Set the authentication mode to **EKS API and ConfigMap**.
6. Wait for the setting to propagate, then deploy the CloudFormation template.

**Via the AWS CLI:**

```bash
aws eks update-cluster-config \
  --name <EKSClusterName> \
  --access-config authenticationMode=API_AND_CONFIG_MAP
```

***

> [Launch CloudFormation Stack](https://us-west-2.console.aws.amazon.com/cloudformation/home?region=us-west-2#/stacks/create/review?templateURL=https://duploservices-ai-access-227120241369.s3.us-west-2.amazonaws.com/aws.yaml) | [Download Template](https://duploservices-ai-access-227120241369.s3.us-west-2.amazonaws.com/aws.yaml) | [GitHub Repo](https://github.com/duplocloud/duplocloud-helpdesk-access)

**What it creates** — four IAM roles, each independently enabled or disabled:

| Role | Policy | Default |
|---|---|---|
| `DuploCloud-AWS-Admin` | `AdministratorAccess` | Off |
| `DuploCloud-AWS-ReadOnly` | `ReadOnlyAccess` | **On** |
| `DuploCloud-EKS-Admin-<ClusterName>` | `AmazonEKSClusterAdminPolicy` (via EKS Access Entry) | Off |
| `DuploCloud-EKS-ReadOnly-<ClusterName>` | `AmazonEKSViewPolicy` (via EKS Access Entry) | **On** |

**Parameters:**

| Parameter | Default | Description |
|---|---|---|
| `EnableAWSAdmin` | `false` | Creates `DuploCloud-AWS-Admin` with `AdministratorAccess` |
| `EnableAWSReadOnly` | `true` | Creates `DuploCloud-AWS-ReadOnly` with `ReadOnlyAccess` |
| `EnableEKSAdmin` | `false` | Creates `DuploCloud-EKS-Admin-<ClusterName>` with cluster admin access |
| `EnableEKSReadOnly` | `true` | Creates `DuploCloud-EKS-ReadOnly-<ClusterName>` with read-only cluster access |
| `EKSClusterName` | *(empty)* | Required if either EKS role is enabled — must match the exact cluster name |
| `HelpdeskAccountId` | *(empty)* | The AWS account ID where HelpDesk is deployed. Sets the IAM trust policy so HelpDesk can assume the created roles. Leave empty for same-account access only. |

Once the stack shows `CREATE_COMPLETE`, copy the relevant Role ARN(s) from the **Outputs** tab and use them as IAM Role credentials in the steps below.

> **Revoking access:** Delete the CloudFormation stack to remove all created roles and trust policies.

***

## Step 1 — Add the AWS Provider

Navigate to **Providers** in the left sidebar, select your tenant (e.g. **IT**), and click the **Cloud** tab. Click **+ Add** in the top-right corner.

![Cloud providers list](../../.gitbook/assets/aws-step-01.png)

Fill in the **Add Provider** form:

* **Name** — a name for this provider (e.g. `AWS-test`)
* **Type** — select `AWS`
* **Account ID** — your AWS account ID (12-digit number)

Click **Create Provider**.

![Add Provider form](../../.gitbook/assets/aws-step-02.png)

The provider appears in the list with a success notification.

![Provider created successfully](../../.gitbook/assets/aws-step-03.png)

### Use your own common IAM policy

Every Resource Group role in the account carries a shared IAM policy, `duplo-rg-common`, which DuploCloud creates and keeps up to date (see [Shared IAM policy](../../marketplace-agents/infrastructure-agent/get-started-aws/provision-new/step-4-environment.md#shared-iam-policy-duplo-rg-common)). If your account's IAM rules don't allow DuploCloud to create or change IAM policies, supply your own instead:

1. In AWS, create a customer-managed IAM policy with the permissions your Resource Group roles need.
2. In the **Add Provider** form (or when editing the provider), add a **Metadata** entry with the key `rgCommonPolicyArn` and the policy's full ARN as the value, for example `arn:aws:iam::123456789012:policy/my-rg-common`.

DuploCloud then attaches your policy to each new Resource Group role and never creates, edits, attaches or detaches `duplo-rg-common` in that account. You own the policy and its attachment to existing roles. DuploCloud only checks that the ARN still points to a policy that exists.

### Set a permissions boundary on DuploCloud's IAM roles

If your organization requires an [IAM permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) on every role, give DuploCloud the boundary policy and it attaches it to every IAM role it creates in the account. These include the roles for Resource Groups, network flow logs, EKS clusters and their node groups, and cluster add-ons such as the autoscaler, the load balancer controller, the EFS CSI driver and ExternalDNS.

1. In AWS, create (or pick) the customer-managed IAM policy to use as the boundary. It must be in the same AWS account as the provider.
2. In the **Add Provider** form (or when editing the provider), add a **Metadata** entry with the key `permissionsBoundaryArn` and the policy's full ARN as the value, for example `arn:aws:iam::123456789012:policy/my-boundary`.

To use a different boundary for one scope, add the same `permissionsBoundaryArn` metadata entry to that scope. A scope's value takes precedence over the provider's.

DuploCloud checks the ARN when you save. It rejects an ARN that isn't an IAM managed policy, or that belongs to a different AWS account. Roles that already exist get the boundary the next time DuploCloud applies the Resource Group, network or cluster they belong to. Leave the entry out and roles are created without a boundary, as before.

{% hint style="info" %}
A permissions boundary caps what a role can do. Make sure your boundary allows the permissions DuploCloud's roles need, or resources that rely on them will fail to deploy.
{% endhint %}

***

## Method 1 — IAM Role

Using an IAM Role is the recommended approach. Instead of storing long-term credentials, DuploCloud assumes a role in your AWS account to perform actions.

> **Important:** You must add the AWS account used by DuploCloud as a **trusted entity** in your IAM role's trust policy. Without this, the role assumption will fail and the agent will not be able to access your AWS resources.

### Step 2 — Add an IAM Role Credential

Click on your new provider to open it, then go to the **Credentials** tab. Click **+ Add**.

In the **Add Credential** modal:

* **Name** — a name for this credential (e.g. `AWS-test-IAM`)
* **Credential Type** — select `IAM Role`
* **IAM Role ARN** — the full ARN of the IAM role to assume (e.g. `arn:aws:iam::774157348504:role/duplocloud-test-role`)

Click **Create**.

![Add IAM Role credential](../../.gitbook/assets/aws-step-04.png)

The credential is created and you are returned to the **Scope** tab.

![IAM Role credential created](../../.gitbook/assets/aws-step-05.png)

### Step 3 — Add a Scope

With the credential in place, click **+ Add** on the **Scope** tab to define what region and resources this scope covers.

* **Name** — a name for this scope (e.g. `AWS-test-IAM-role`)
* **Credential** — select the IAM Role credential you just created
* **Region** — select the AWS region (e.g. `US East (N. Virginia) | us-east-1`)
* **Resource Types** — select specific resource types or choose `All Resources`
* **Tags** — optionally filter by resource tags

Click **Create**.

![Add Scope for IAM Role](../../.gitbook/assets/aws-step-06.png)

### Step 4 — Use the Scope in a Ticket

Go to **HelpDesk** and create a new ticket. In the scope selector, choose the IAM Role scope you created under your provider.

![Selecting the IAM Role scope](../../.gitbook/assets/aws-step-07.png)

Type your request and click **Create Ticket**.

![Ticket with IAM Role scope selected](../../.gitbook/assets/aws-step-08.png)

### Step 5 — Output

The agent uses the IAM Role to authenticate with AWS and execute the request. Results appear in the ticket thread.

![Agent processing with IAM Role](../../.gitbook/assets/aws-step-09.png)

![S3 bucket list output — IAM Role method](../../.gitbook/assets/aws-step-10.png)

***

## Method 2 — Access Key

You can also authenticate using an AWS Access Key ID and Secret Access Key. This creates long-term credentials stored in DuploCloud.

### Step 2 — Add an Access Key Credential

On the **Credentials** tab of your provider, click **+ Add**.

In the **Add Credential** modal:

* **Name** — a name for this credential (e.g. `AWS-test-key`)
* **Credential Type** — select `Access Key`
* **Access Key ID** — your AWS Access Key ID (e.g. `AKIA3IP27V2ME5MWITWV`)
* **Password** — enter your **Secret Access Key** here

> **Note:** The **Password** field in the Access Key credential form corresponds to your AWS Secret Access Key. For added safety, it is also recommended to add the Secret Access Key as an additional **Credential Field** (key: `secretaccesskey`, type: `String`, sensitive: on) so that it is explicitly available to the agent.

Click **Create**.

![Add Access Key credential](../../.gitbook/assets/aws-step-13.png)

### Step 3 — Add a Scope

On the **Scope** tab, click **+ Add**. The existing IAM Role scope (if created) will already be listed.

![Scope tab with existing IAM Role scope](../../.gitbook/assets/aws-step-14.png)

Fill in the scope form for the Access Key credential:

* **Name** — a name for this scope (e.g. `AWS-test-key`)
* **Credential** — select the Access Key credential you just created
* **Region** — select the AWS region
* **Resource Types** — select specific resource types or `All Resources`

Click **Create**.

![Add Scope for Access Key](../../.gitbook/assets/aws-step-15.png)

### Step 4 — Use the Scope in a Ticket

Go to **HelpDesk** and create a new ticket. In the scope selector, choose the Access Key scope. Both the IAM Role and Access Key scopes for your provider will appear in the dropdown.

![Selecting the Access Key scope](../../.gitbook/assets/aws-step-16.png)

Type your request and click **Create Ticket**.

![Ticket with Access Key scope selected](../../.gitbook/assets/aws-step-17.png)

### Step 5 — Output

The agent authenticates using the Access Key and returns results in the ticket thread.

![S3 bucket list output — Access Key method](../../.gitbook/assets/aws-step-18.png)

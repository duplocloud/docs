---
description: Use the Cloud Setup agent to deploy your own DuploCloud portal in your AWS, Azure or Google Cloud account, step by step.
---

# Deploy Your Portal to Your Cloud

Cloud Setup is a free agent from the [Agent Marketplace](../marketplace.md) that deploys your own DuploCloud portal in **your** AWS, Azure or Google Cloud account. You pick a connected cloud provider and answer a short wizard. You review exactly what will be created, then approve it. When it finishes, Cloud Setup gives you the portal URL, and your new portal is ready to work its first ticket: the agent, an LLM provider, models, a starter persona and a workspace are set up for you.

Most problems come from a missing prerequisite, so read [What you need first](#what-you-need-first) and your cloud's page before you start.

If you already run Kubernetes and want to install the portal with Helm yourself, use the [Systems Integrator Installation Guide](systems-integrator-installation-guide.md) instead.

***

## Find Cloud Setup

1. In your DevKit or portal, open **Marketplace > Agent Marketplace**, find **Cloud Setup** and select **Activate**. Cloud Setup is free. See [Activate and Manage Agents](../../armor/manage-agents.md).
2. Open **Settings > Cloud Setup** in the admin menu. This page lists your deployments, including any it finds in your connected cloud accounts under **Found in your cloud**. Start a new deployment from here.

Cloud Setup is an admin tool. Platform administrators can use all of it. To let someone plan or deploy without making them an administrator, give them a permission set on the **Admin Workspace** that includes the Cloud Setup permissions (`cloud-deployment.plan`, `cloud-deployment.apply`, `cloud-deployment.secrets`, `cloud-deployment.license`, and `cloud-deployment.destroy` for removing a deployment).

***

## What you need first

These apply to every cloud. Each cloud has its own list too: [AWS](aws-installation.md#prerequisites), [Azure](azure-installation.md#prerequisites) and [Google Cloud](gcp-installation.md#prerequisites).

| Requirement | Details |
| --- | --- |
| **Cloud Setup activated** | See [Find Cloud Setup](#find-cloud-setup). |
| **A connected cloud provider** | A provider for your AWS account, Azure subscription or Google Cloud project, attached to your workspace, with the permissions your cloud's page lists. See [Connecting Providers](../integrating-providers/README.md). |
| **Two hostnames** | One for the portal and one for the web terminal, for example `duplo-ai.example.com` and `duplo-ai-xterm.example.com`. |
| **DNS and a TLS certificate** | How depends on your cloud: on AWS and Google Cloud the certificate can be issued for you; on Azure you bring one. See your cloud's page. |
| **Model access in your cloud** | Your portal's agent uses Anthropic Claude models through your cloud's own AI service. Each cloud needs a one-time step before Claude can be used. See [Claude model access](#claude-model-access). |
| **A license** | The wizard registers a license for your portal's URL. By default it reuses your DevKit license. You can also paste a license token from the [DuploCloud Console](https://console.duplocloud.com). See [License](../licensing.md). |
| **Outbound HTTPS** | The DevKit must reach GitHub (to download OpenTofu once), `registry.opentofu.org` (provider downloads), your cloud's APIs and the DuploCloud Console. |

Nothing is created in your account until you review a plan and approve it.

***

## Claude model access

Your new portal is ready to work tickets as soon as it is deployed. Cloud Setup creates an LLM provider for your cloud's AI service that signs in with a cloud identity, with no stored API key. It also registers the Claude models and picks a default. Each cloud has a one-time requirement before Anthropic models can be used:

| Cloud | AI service | What you need to do |
| --- | --- | --- |
| **AWS** | Amazon Bedrock | Anthropic requires your company's name, website and industry once per AWS account. Enter them on the Helpdesk step and Cloud Setup submits them to AWS. See [AWS: Claude model access](aws-installation.md#claude-model-access). |
| **Azure** | Microsoft Foundry | Microsoft requires your organization's name, industry and country before it deploys an Anthropic model, and your subscription needs Claude quota. See [Azure: Claude model access](azure-installation.md#claude-model-access). |
| **Google Cloud** | Vertex AI | Enable the Anthropic Claude models in Vertex AI Model Garden, once per project. See [Google Cloud: Claude model access](gcp-installation.md#claude-model-access). |

If a requirement is missing, the deployment still completes and you can sign in, but no LLM provider is created. See [If your portal has no LLM after deploying](#if-your-portal-has-no-llm-after-deploying).

***

## Deploy your portal

Open **Settings > Cloud Setup** and start a new deployment. The wizard takes you through these steps in order. The numbered steps across the top show your progress. The steps are the same on every cloud, except that Google Cloud has no **Cluster add-ons** step, so its later steps are numbered one lower.

| Step | What you do |
| --- | --- |
| **1. Cloud** | Choose **Amazon Web Services**, **Microsoft Azure** or **Google Cloud**. |
| **2. Provider** | Choose one of the providers for that cloud attached to your workspace. The wizard connects to the account and shows the account, subscription or project ID. If none is listed, add a provider, then refresh. |
| **3. Deployment** | Enter a **Deployment name**, an optional description and the **region**. Everything is created in that region. |
| **4. Network** | Create a new network (recommended) or use an existing one: a VPC on AWS and Google Cloud, or a resource group, virtual network and Application Gateway on Azure. On Azure you also enter your TLS certificate here. |
| **5. Cluster** | Create a new Kubernetes cluster (recommended: EKS, AKS or GKE) or use an existing one. Set the Kubernetes version, node size and node counts. |
| **6. Storage** | Create or reuse the shared file storage and object storage: EFS and S3 on AWS, Azure Files on Azure, Filestore and Cloud Storage on Google Cloud. |
| **7. DNS & certificate** | Enter the portal URL and terminal URL, and choose how DNS and the HTTPS certificate are handled. |
| **8. Cluster add-ons** | AWS and Azure only. Install the add-ons the portal needs, or confirm that your cluster already has them. |
| **9. Helpdesk** | Choose how the first admin signs in and list the admin emails. On Azure, also enter your organization's details for Claude. |
| **10. License** | Get a license for your portal's URL automatically, or paste one. |
| **11. Review** | Check every answer, then save. |

<figure><img src="../../.gitbook/assets/cloud-deploys-wizard-cloud.png" alt="Cloud Setup wizard, step 1 of 11, with Amazon Web Services, Google Cloud and Microsoft Azure to choose from"><figcaption><p>Step 1: choose the cloud.</p></figcaption></figure>

If no provider for your cloud is attached to your workspace yet, the **Provider** step asks you to connect one first. Choose **Open Providers**, add the provider, then choose **Refresh**.

<figure><img src="../../.gitbook/assets/cloud-deploys-wizard-provider.png" alt="Cloud Setup wizard, step 2 of 11, showing Connect an AWS account first with Open Providers and Refresh buttons"><figcaption><p>Step 2 on AWS before a provider is connected.</p></figcaption></figure>

{% hint style="info" %}
The deployment name must be 3 to 32 characters: lowercase letters, digits and dashes, starting with a letter. It names your Terraform state and your license environment, so it **cannot be changed later**.
{% endhint %}

Each step with an existing-resource option shows a dropdown of what Cloud Setup finds in your account. See [Use your existing network or cluster](#use-your-existing-network-or-cluster).

### DNS and certificate

You choose one of three modes on the **DNS & certificate** step:

| Mode | What happens |
| --- | --- |
| **Route 53 (automatic)** | You pick a hosted zone. Cloud Setup creates the certificate and its validation records, and creates the portal's DNS records for you. The portal URL must sit inside the zone you pick. |
| **Use an existing certificate** | You pick an ACM certificate that covers both hostnames. Nothing is created in DNS. After the deploy you create the final DNS records yourself. |
| **I'll use a different DNS provider** | Cloud Setup creates the certificate only. You add the validation records and the final records at your DNS provider. |

With a different DNS provider, the deployment pauses after the infrastructure is created. It shows the validation records to add, then waits for you to confirm. Validation usually takes a few minutes and can take up to 45.

Use hostnames on a domain your company owns. On the free tier, DuploCloud refuses a hostname on a domain that another company has registered with DuploCloud. For example, if another company registered `example.com`, you can't use `helpdesk.example.com`. The **License** step then sends you back to the **DNS & certificate** step with **Some fields are invalid.** Choose hostnames on your own domain.

#### Using a different DNS provider

On AWS, your DNS provider must accept the certificate validation records from AWS Certificate Manager. These are CNAME records with long, generated names and values. Most providers accept them.

When the deploy finishes, create two CNAME records at your provider, both pointing at the load balancer's hostname: one for the portal hostname and one for the terminal hostname. The **Helpdesk is live** page lists both. If it says the load balancer is still starting, choose **Refresh** after a few minutes.

On Azure, you create A records for both hostnames between the two stages instead. See [Azure: Prerequisites](azure-installation.md#prerequisites).

### First login

On the **Helpdesk** step, choose how the first admin signs in:

* **Admin email and password.** This is the default. The password must be at least 8 characters.
* **Google sign-in.** Enter your Google client ID and client secret.
* **Microsoft sign-in.** Enter your Microsoft client ID, tenant ID and client secret.

Use **Admin emails** to list everyone who should get full administrative access. Passwords and client secrets are not shown in the review or the logs.

### Review the plan

After you save, Cloud Setup works out what it will create and shows it to you first. **Nothing changes in your account until you approve.** The deployment runs in two stages, and each has its own plan:

1. **Infrastructure plan.** The network, cluster, storage, certificate and DNS. Review it, then choose **Deploy infrastructure**.
2. **Application plan.** The add-ons and the portal itself, installed on your cluster. Review it, then choose **Deploy Helpdesk**.

If you change any answer after a plan, the plan is marked out of date and you review a new one. An apply always uses the plan you reviewed.

### Apply and finish

Each deploy runs inside the Cloud Setup agent, not through an AI model. You can watch the live log and safely leave the page. When the second stage finishes, the page shows **Helpdesk is live** with your portal URL and how to sign in for the first time.

If the load balancer is still starting, the page says so. Choose **Refresh** after a few minutes. If you chose a different DNS provider, the page lists the DNS records to create at your provider.

If a run fails, the page shows what went wrong and nothing else happens until you choose what to do next. A failed apply is not retried. Fix the cause and review a new plan.

***

## What gets created

With the recommended options, Cloud Setup creates these resources in your account:

| Resource | Purpose |
| --- | --- |
| **VPC** | Public and private subnets across three zones, with a NAT gateway |
| **EKS cluster and node group** | Runs the portal |
| **EFS file system** | Shared storage for agent working directories and generated files |
| **S3 buckets** | Files and user data |
| **ACM certificate** | HTTPS for the portal and terminal URLs |
| **Route 53 records** | Only in Route 53 mode |
| **Cluster add-ons** | AWS Load Balancer Controller, EFS CSI driver, external-dns (Route 53 mode only) and a storage class |
| **The portal** | The DuploCloud portal installed with its Helm chart in its own namespace, with IAM roles for its services |
| **A state bucket** | One S3 bucket per account holding the deployment's state |

The state bucket is private, versioned and encrypted. It also stores the details that let you [find and take over the deployment](#take-over-an-existing-deployment) later. Everything stays in your account.

***

## Use your existing network or cluster

Each infrastructure step offers an option to use something you already have instead of creating it, such as a VPC, a Kubernetes cluster, file storage, a bucket or the cluster add-ons. Your cloud's page lists what it can adopt. Resources you adopt are **used as-is and never modified**.

Cloud Setup checks an adopted resource before it plans. A failed check blocks you with an explanation and a **Re-check** button. Some checks only warn.

| Resource | What is checked |
| --- | --- |
| **VPC** | The private subnets route to a NAT gateway, so worker nodes can reach the internet. |
| **EKS cluster** | The provider has cluster-admin access, and the cluster has an IAM OIDC provider. A warning appears if the cluster is in a different VPC from the one you chose. |
| **EFS file system** | It has mount targets in the private subnets you chose, and its security groups allow NFS (TCP 2049) from the cluster nodes. |
| **Cluster add-ons** | The `ai-studio-efs` storage class exists. Warnings appear if the load balancer controller, EFS CSI driver or external-dns is missing. |

***

## Take over an existing deployment

Each deployment records its details in the state bucket in your own account. That means you can manage it again after a DevKit reset, or from a colleague's DevKit.

1. Open **Cloud Setup**. Under **Found in your cloud**, the DevKit lists deployments it finds in the accounts of your connected providers. Choose **Scan again** to refresh the list.
2. Choose **Manage** next to the deployment.
3. Choose **Check for changes**. Cloud Setup compares what is running with what the deployment describes. Nothing changes until you approve.

Taking over does not register a new license. To stop managing a deployment from this DevKit without touching your cloud, choose **Stop managing**. To remove the infrastructure, choose **Destroy**.

***

## If your portal has no LLM after deploying

When the portal comes up, a one-time setup step creates the agent, LLM provider, models, starter persona and workspace. If your cloud refuses the Claude models, that step still creates everything else and skips the LLM provider. Its log names the cause and the fix:

| Message in the setup log | Cloud | Fix |
| --- | --- | --- |
| `Azure deploys Claude only with the organization that will use it` | Azure | Enter your organization name, industry and country on the Helpdesk step of Cloud Setup. See [Azure: Claude model access](azure-installation.md#claude-model-access). |
| `Anthropic models are not available to this Azure subscription` | Azure | Your subscription can't deploy Anthropic models, or has no Claude quota in the region. See [Azure: Claude model access](azure-installation.md#claude-model-access). |
| `Claude is not enabled in Vertex AI Model Garden for project ...` | Google Cloud | Enable the models in Model Garden. See [Google Cloud: Claude model access](gcp-installation.md#claude-model-access). |
| `Vertex AI refused Claude for project ...` | Google Cloud | Enable the models in Model Garden, and check that the Vertex service account has the Vertex AI User role. See [Google Cloud: Claude model access](gcp-installation.md#claude-model-access). |

After you fix the cause, add the LLM provider and models yourself under **AI Admin**, or ask your DuploCloud contact to re-run the setup step.

***

## Other installation guides

* [Systems Integrator Installation Guide](systems-integrator-installation-guide.md): install the portal with Helm into a Kubernetes cluster you manage.

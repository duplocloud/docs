---
description: >-
  If your question isn't answered here, reach out to the team at
  support@duplocloud.net or contact us on Slack.
---

# FAQs

## Getting Started

<details>

<summary>What is DuploCloud, and how is it built?</summary>

DuploCloud is a platform for building and running AI agents that work on your infrastructure: AWS, Azure, GCP, Kubernetes, Git and the DevOps tools around them. It has three parts:

1. **ARMOR** runs Claude as a service your team can share. It provides workspaces, role-based access control, providers, credentials and token management.
2. **Agents** are complete applications built on ARMOR, each with its own UI, API and MCP server. Use ready-made agents from the [Agent Marketplace](marketplace-agents/README.md) or build your own.
3. **Agent Studio and the DevKit** are where you build agents. You describe what the agent should do in plain English, and it is built and deployed for you.

You can try the whole platform on your own machine with the [DevKit](getting-started/install-the-devkit.md). For your team, the portal runs in a Kubernetes cluster in your own cloud account. Your existing Terraform, clusters and pipelines are not migrated or replaced: agents reach them through the [Providers](armor/providers/README.md) and scopes you control.

See [The Three-Layer Architecture](introduction/the-three-layer-architecture.md) for details.

</details>

<details>

<summary>What makes DuploCloud different from using Claude Code or similar AI coding tools?</summary>

DuploCloud is a platform for teams, not a single-user coding assistant. The key differences:

**1. Shared system of intelligence — context doesn't live on individual laptops.** With Claude Code or Cursor, every session starts from scratch. Work done by one engineer isn't visible to teammates, investigations can't be handed off mid-task, and the same context has to be re-established every time. DuploCloud keeps every ticket and its outcome in a shared workspace, and [Agent Memories](armor/agents/agent-memories.md) carry your conventions into every new ticket, so the agent asks fewer questions the second time.

**2. Team collaboration and handoff.** A task started by one engineer can be continued by another without losing context. Projects, tickets and plans are visible across the team in a shared workspace, and the agent can work on several team members' tasks at once.

**3. Scale and security — credentials managed centrally, not tied to individual laptops.** DuploCloud manages credentials at the platform level, and the LLM never sees raw credentials. Each ticket is limited to the scopes selected for it, so the agent can't reach outside the repositories and cloud accounts you allowed.

**4. Always-on, not session-bound.** A long-running task continues after hours, results are surfaced when complete, and the system keeps working while the team is offline.

If your team already uses Claude Code, the two work together: the [DevKit](getting-started/install-the-devkit.md) works as a Claude Code plugin for building agents, and the [Duplo Claude Plugin](armor/additional-components/duplo-claude-plugin.md) links Claude Code sessions to DuploCloud projects and tickets.

</details>

<details>

<summary>We already have DevOps engineers. Why would we use DuploCloud?</summary>

The same reason companies with thousands of software engineers still give every developer Claude Code or Cursor: AI tools act as a force multiplier, not a replacement. Your engineers direct the work; DuploCloud's agents handle the repetitive and time-consuming parts — routine infrastructure tickets, compliance checks, PR reviews, Kubernetes upgrades, cost analysis — so your team can focus on higher-leverage work.

For teams with lean or overloaded DevOps functions, this means eliminating the intake ticket backlog and reducing context-switching. For larger teams, it means running complex projects in parallel rather than sequentially, and removing single points of failure when engineers are unavailable.

DuploCloud also handles work that falls between the cracks of typical DevOps tooling: tribal knowledge documentation, cross-environment compliance scanning, and ongoing infrastructure hygiene — work that's important but rarely urgent enough to get prioritised.

</details>

<details>

<summary>We don't have a dedicated DevOps engineer. Is DuploCloud a viable alternative to hiring one?</summary>

For many teams, yes. The platform works continuously — tickets can run after hours and agents can watch your environment around the clock.

The clearest fit is teams where routine deployments, compliance checks, cost optimisation and incident triage consume significant engineering time that your existing team has to absorb.

DuploCloud is not a substitute for a senior engineer making complex architectural decisions. But for the recurring, execution-heavy work that typically occupies most of a DevOps engineer's time, the platform handles it faster.

A practical way to find out is to try it against tasks from your actual backlog: start free with the [DevKit](getting-started/install-the-devkit.md), or contact the team to scope a guided evaluation.

</details>

<details>

<summary>How long does it take to get started?</summary>

* **The DevKit** installs with one script on your machine. From there you can connect a provider and [activate a Marketplace agent](getting-started/try-a-marketplace-agent.md) in a few minutes.
* **Your first agent** built from one of the [worked examples](getting-started/build-your-own-agent/README.md) takes a couple of hours.
* **A shared portal in your own cloud** is deployed with the Cloud Setup wizard. Allow time to review the plan, and for DNS and certificate validation, which can take up to 45 minutes. See [Deploy to Your Cloud](getting-started/deploy-to-your-cloud.md).

</details>

<details>

<summary>What does DuploCloud set up for us during onboarding?</summary>

It depends on how you start:

* **Self-serve.** You install the DevKit, connect your providers and deploy your portal with Cloud Setup yourself. The [Quick Start](getting-started/choose-your-path.md) walks through each step, and the DuploCloud community on Slack can help.
* **With DuploCloud's team.** On Pro and Enterprise plans, a Forward Deployed Engineer onboards your team: setting up your portal, connecting your cloud and Git providers, configuring workspaces, skills and scopes, and helping you choose the agents and services that fit. See [pricing](https://duplocloud.com/pricing/) for what each plan includes.

</details>

<details>

<summary>What responsibilities remain with our team after onboarding?</summary>

Agents act on your behalf, within the access and approvals you set. Your team decides which agents to run, which providers and scopes they can use, and which actions need a person's approval, and reviews what the agents propose and produce. Your team also keeps ownership of your applications — the code, the containers and everything inside them.

How much hands-on help you get from DuploCloud's engineers depends on your plan. Pro and Enterprise include 24×7 support, and Expert Services add DuploCloud engineers working with your team on migrations, day-2 operations, on-call SRE and compliance programs. See [pricing](https://duplocloud.com/pricing/).

</details>

<details>

<summary>Who performs the day-to-day DevOps work — the AI agents, DuploCloud engineers, or our team?</summary>

All three, depending on the work and your plan:

* **Agents** do the execution — running commands, generating infrastructure plans, analysing logs, producing diffs and surfacing results. Commands that aren't pre-approved wait for a person's approval.
* **Your engineers** direct priorities, review and approve proposed changes, and own the application layer. The platform is self-service: your team can run tickets directly.
* **DuploCloud's engineers** help according to your plan: community support on Starter, 24×7 support and Forward Deployed Engineer onboarding on Pro and Enterprise, and hands-on Expert Services (such as an SRE service or FedRAMP managed service) as add-ons. See [pricing](https://duplocloud.com/pricing/).

</details>

<details>

<summary>Does deploying DuploCloud change or disrupt our existing infrastructure?</summary>

No. The portal installs with its Helm chart in its own namespace. If you choose to reuse an existing network, cluster or storage in Cloud Setup, those resources are used as-is and never modified, and nothing is created until you review and approve the plan. Your Terraform state, Kubernetes manifests, CI/CD pipelines and running workloads are not touched.

If you choose to stop using DuploCloud, your infrastructure continues running exactly as it was; nothing is locked in.

</details>

<details>

<summary>Why is a new namespace created during deployment? Will it interfere with our existing workloads?</summary>

The new namespace is specifically designed to enforce isolation from your existing workloads. Your current services and infrastructure are unaffected.

</details>

<details>

<summary>Do we need a separate portal for each environment (prod, staging, dev)?</summary>

Usually not. One portal can connect many cloud accounts and clusters as providers, and workspaces and scopes keep production and non-production access separate. Users only reach what their permission sets allow, so adding a developer to the portal doesn't give them production access.

Each portal is its own environment with its own license, bound to its hostname. Run more than one only when you need them fully separated.

</details>

<details>

<summary>Can DuploCloud scan our existing infrastructure and identify what still needs to be done?</summary>

Yes — this is the standard starting point for any [Project](armor/projects.md). When you create a Project, you give the agent access to your Git repositories and cloud accounts through scopes. The agent drafts a spec of the current state and your goals, then a plan, and generates tasks only for what's missing or non-compliant with the target.

If you're partway through a migration, the agent picks up from where your team left off — assessing the current state, identifying the remaining gaps, and producing a prioritised task list. You don't start from scratch.

</details>

<details>

<summary>What cloud providers and platforms are supported?</summary>

| Category             | Supported                                                                                   |
| -------------------- | ------------------------------------------------------------------------------------------- |
| Cloud                | AWS, Azure, GCP                                                                             |
| Kubernetes           | EKS, AKS, GKE, self-managed and on-prem Kubernetes                                          |
| Git                  | GitHub, GitLab, Bitbucket                                                                   |
| Observability        | Datadog, New Relic, Sentry                                                                  |
| Incident management  | PagerDuty                                                                                   |
| GRC                  | Vanta, Drata                                                                                |
| Other tools          | Jira, Notion, Heroku                                                                        |
| Extended access      | MCP servers (any system with an MCP endpoint), such as [Linear](getting-started/integrating-mcp-servers/linear.md) |

See [Connecting Providers](getting-started/integrating-providers/README.md) for setup instructions for each one.

</details>

<details>

<summary>Do you support self-hosted or on-premise deployments?</summary>

Yes. DuploCloud always runs in your environment, never as a shared service:

* **Your cloud account.** Cloud Setup deploys the portal into your AWS, Azure or GCP account.
* **Your own Kubernetes.** The portal is a single Helm chart that runs on any conformant Kubernetes cluster, including self-managed clusters on-premises. See [Install with Helm](getting-started/installation/systems-integrator-installation-guide.md).
* **Air-gapped sites** can use an offline license that never contacts DuploCloud. See [Licensing](getting-started/licensing.md).
* **Your machine.** The DevKit runs the whole platform locally.

</details>

<details>

<summary>How are updates and security patches delivered?</summary>

The portal ships as a Helm chart. You upgrade with `helm upgrade`, and you choose when — nothing is applied to your environment without you. Portals deployed with Cloud Setup can be checked for drift with **Check for changes**. Release notes for every version are in [Product Updates](product-updates.md).

Agents update on their own schedule: an administrator updates a Marketplace agent from **Administration → Marketplace**, and a new version loads in the background without restarting the portal. See [Activate and Manage Agents](armor/manage-agents.md).

</details>

## DevKit and Deployment

<details>

<summary>What is the DevKit, and is it free?</summary>

The [DevKit](getting-started/install-the-devkit.md) runs the whole DuploCloud platform in containers on your own machine. You can connect your cloud accounts, try Marketplace agents, and build your own agents with Claude Code.

It's free to start. The first time you run it, the DevKit requests a trial license for the email address you give it, and DuploCloud sends a verification link. See [Licensing](getting-started/licensing.md).

</details>

<details>

<summary>Should we use the DevKit or deploy DuploCloud to our cloud?</summary>

The DevKit is for you, on your machine — for trying agents and building your own. To let your team share agents, tickets and workspaces, deploy a portal into your own AWS, Azure or GCP account.

You can deploy from the DevKit with the free Cloud Setup agent, or yourself with Terraform or Helm. See [Deploy to Your Cloud](getting-started/deploy-to-your-cloud.md).

</details>

<details>

<summary>What does Cloud Setup create in our cloud account?</summary>

Cloud Setup uses the provider you connected in your own DevKit — you don't share cloud credentials with DuploCloud. It shows you an infrastructure plan and an application plan, and nothing is created until you approve each one. With the recommended options, it creates:

**AWS**

* VPC with public and private subnets in three zones, and a NAT gateway
* EKS cluster with a managed node group
* EFS file system for shared agent storage
* S3 buckets for files and user data
* ACM certificate, and Route 53 records if you choose Route 53 mode
* Cluster add-ons: AWS Load Balancer Controller, EFS CSI driver and external-dns
* The portal, in the `helpdesk` namespace, with IAM roles for its services and for Bedrock
* An S3 state bucket (private, versioned and encrypted)

**Azure**

* Resource group and virtual network with a NAT gateway
* Application gateway as the public entry point
* AKS cluster with workload identity
* Azure Files (NFS) shared storage, reached through a private endpoint
* Microsoft Foundry account for Claude (keyless) and a managed identity for the portal
* The portal, in the `helpdesk` namespace
* A storage account for deployment state

**GCP**

* VPC with Cloud NAT
* Regional GKE Standard cluster with private nodes and Workload Identity
* Filestore shared storage (or an existing share)
* Cloud Storage buckets for files and user data
* Google-managed certificate
* Keyless service accounts for the portal and Vertex AI
* The portal, in the `helpdesk` namespace
* A Cloud Storage state bucket

You can reuse an existing network, cluster, storage or bucket instead; reused resources are never modified. Cloud costs depend on your region and on what you reuse. LLM usage is billed separately by your model provider. See [Cloud Setup](getting-started/installation/README.md) and the [AWS](getting-started/installation/aws-installation.md), [Azure](getting-started/installation/azure-installation.md) and [GCP](getting-started/installation/gcp-installation.md) pages for details.

</details>

<details>

<summary>Can we install DuploCloud with Helm on our own Kubernetes cluster?</summary>

Yes. The [Systems Integrator guide](getting-started/installation/systems-integrator-installation-guide.md) covers installing the Helm chart yourself and lists what the cluster must provide: ingress, shared (RWX) and block storage, TLS, DNS, an identity provider and access to an LLM. It has been tested on EKS, AKS, GKE and self-managed clusters.

</details>

<details>

<summary>How does licensing work?</summary>

Every DuploCloud deployment needs a license issued by DuploCloud:

* **Trial** — for the DevKit, bound to your email address and requested automatically on first run.
* **Free-tier environment** — for a portal in your own cloud, bound to the portal's hostname.
* **Customer** — for production deployments, issued through your account team.

The license sets the limits the platform enforces, shown on the portal's **License** tab. Without a valid license, existing work keeps running but creating anything new is blocked. See [Licensing](getting-started/licensing.md).

</details>

<details>

<summary>What is the DuploCloud Console?</summary>

The [DuploCloud Console](getting-started/console.md) is your DuploCloud account, separate from your portal and DevKit. It's where you get and renew licenses, manage your environments, activate and buy agents, and manage the people in your company.

</details>

## Agents & Marketplace

<details>

<summary>What's the difference between an agent, a persona and a skill?</summary>

* **An agent** is the AI worker plus everything around it. The [Duplo Agent](armor/agents/README.md) is the built-in agent that works on your tickets and projects. Marketplace agents and agents you build add their own pages, workflows, APIs and skills to the portal.
* **A skill** is a folder of instructions, plus optional scripts and templates, that teaches the agent how to do one kind of task. See [Skills](armor/skills/README.md).
* **A persona** bundles skills for a role, with an optional system prompt. You pick personas when you create a ticket. See [Personas](armor/personas.md).

What the agent can access is set separately, by the [scopes](armor/providers/README.md) attached to the workspace and ticket.

</details>

<details>

<summary>What are Marketplace agents, and which are available?</summary>

Marketplace agents are ready-made agents built and maintained by DuploCloud. An administrator activates them from **Administration → Marketplace**. They include [Security Center](marketplace-agents/security-center/README.md), [AWS Cost Intelligence](marketplace-agents/aws-cost-intelligence/README.md), [SRE Workbench](marketplace-agents/sre/README.md), [DAST](marketplace-agents/dast/README.md), [Standard Observability](marketplace-agents/standard-observability/README.md), [GitHub CI/CD Workflows](marketplace-agents/github-ci-cd-workflows/README.md), [Instance Scheduler](marketplace-agents/instance-scheduler/README.md), [Kubernetes Upgrader](marketplace-agents/kubernetes-upgrade/README.md), [CVE Patch Agent](marketplace-agents/cve-agent/README.md), the [Infrastructure Agent](marketplace-agents/infrastructure-agent/README.md) and the [Terraform Agent](marketplace-agents/terraform-agent/README.md).

See [Marketplace Agents](marketplace-agents/README.md) for the full list and [Agent Marketplace and Buying Agents](getting-started/marketplace.md) for how to get them.

</details>

<details>

<summary>Can we build and deploy our own agents?</summary>

Yes. Describe what the agent should do in plain English, then build it with Agent Studio in your portal, or in the DevKit with Claude Code. [Build Your Own Agent](getting-started/build-your-own-agent/README.md) has worked examples for AWS, Azure, GCP, Kubernetes, Git and other tools.

A build produces one file, `agent.zip`. You can upload it in the portal, or push it from the DevKit or CI. See [Deploy Your Own Agents](getting-started/deploy-your-own-agents.md). Your agents stay private to your company.

</details>

<details>

<summary>Are agents and skills built only by DuploCloud, or can others contribute?</summary>

Marketplace agents and the built-in platform skills are built and maintained by DuploCloud, in close collaboration with customers and partners, and only DuploCloud publishes agents to the Agent Marketplace. Each one ships with a quality bar and has been validated against real workloads.

The platform is fully extensible. You can build your own private agents, write your own skills, override the built-in platform skills, or add skills published by third-party vendors — for example, HashiCorp's Terraform skills, Pulumi's skills or Microsoft's Azure skills. See [Skills](armor/skills/README.md).

</details>

<details>

<summary>What are platform skills, and can we change them?</summary>

Platform skills are built-in skills that load automatically for certain kinds of ticket, such as resource and project tickets. You can't edit them directly. To change how the agent handles those tickets, create your own skill and add a Skill Mapping override for that ticket type. Overrides apply across the whole platform. See [Platform Skills and Overrides](armor/skills/platform-skills-and-overrides.md).

</details>

<details>

<summary>What exactly counts as a ticket?</summary>

A ticket is a task you give the agent. Each ticket is its own Claude session, limited to the scopes and command permissions chosen for it. You can create one directly from the HelpDesk, or a [Project](armor/projects.md) creates tickets from its plan. See [Tickets](armor/tickets.md).

</details>

<details>

<summary>Do you use MCP servers or APIs to access AWS, Kubernetes, etc.?</summary>

It depends on the agent and the task. For AWS and Kubernetes, the agent primarily uses the CLI — LLMs have strong CLI comprehension and it provides precise, auditable execution. For third-party systems that publish MCP servers (observability tools, ticketing systems, etc.), DuploCloud uses those MCP endpoints directly. See [MCP Servers](armor/mcp-servers/README.md).

The agent runtime is flexible too: you can register your own agent runtime as an Agent SDK.

</details>

<details>

<summary>How do you handle long-running jobs?</summary>

Every task runs inside a ticket, not a browser session, so it keeps running and recording its progress when you close the page. You or a colleague can come back to it at any time. Long conversations are compacted automatically as they approach the model's context limit, so the agent keeps going instead of failing.

Agents built for long operations, such as Kubernetes Upgrader or CVE Patch Agent, run them as tracked jobs with their own status and limits.

</details>

<details>

<summary>Is agent memory persistent?</summary>

Yes. Each workspace has [Agent Memories](armor/agents/agent-memories.md): short Markdown notes about your team, conventions, projects and references that the agent loads on every ticket in that workspace. Memories are curated by your administrators, not silently inferred by the agent. Workspace memory is on by default, and any ticket can opt out.

Separately, every ticket keeps its full history and files in the workspace, so colleagues and later tickets can build on earlier work.

</details>

<details>

<summary>How are Agent Memories different from the Knowledge Base?</summary>

* **[Agent Memories](armor/agents/agent-memories.md)** are short facts and conventions written by your administrators. They load on every ticket in the workspace.
* **The [Knowledge Base](armor/knowledge-base.md)** holds your own documents, such as runbooks, architecture notes and PDFs, in a vector database. The agent searches it read-only, and only on tickets that have the Knowledge Base's scope attached.

</details>

<details>

<summary>How do you give the AI agent context?</summary>

Context comes from several layers, assembled for each ticket:

1. **Scopes** — the cloud accounts, clusters, repositories and tools the ticket can use. The LLM never sees raw credentials.
2. **Personas and skills** — role-based bundles of instructions, scripts and templates that encode how your team does the work.
3. **Agent Memories** — workspace facts and conventions loaded on every ticket.
4. **Knowledge Base** — read-only search over your own documents, when its scope is attached.
5. **Ticket context** — the files you attach and the conversation so far, plus the workspace's shared history.

</details>

<details>

<summary>Does the agent ask clarifying questions when a task is underspecified?</summary>

Yes — this is built into the Project flow. When you create a [Project](armor/projects.md), the first step is a spec: the agent interviews you, surfaces the configuration decisions that matter, and drafts a structured description of what it understands you want before doing anything.

The spec phase exists for the "I don't know what I don't know" problem — it prompts for choices you might not have thought to specify (retention policies, failover behaviour, access patterns, environment boundaries) rather than silently assuming defaults. Once you've reviewed and confirmed the spec, the agent generates a plan and task list for your approval before any execution begins.

On individual tickets, the agent can stop and ask you a question mid-task instead of guessing. Conventions you record as Agent Memories apply on every ticket in the workspace, so you don't have to repeat them.

</details>

<details>

<summary>Does DuploCloud's AI actually execute tasks, or does it just give recommendations?</summary>

It executes. When assigned a ticket, the agent runs real commands against your infrastructure — `kubectl` operations, cloud CLI calls, Terraform plans and applies — and surfaces the results for your review.

By default, the agent asks before every command that isn't pre-approved: it shows the command, and you approve or reject it. Administrators can pre-approve or block command patterns, and each Marketplace agent's **Permissions and Safety** page lists what it does on its own and what needs approval.

This is different from advisory tools that generate recommendations you implement manually. The work happens inside DuploCloud, with a person in the approval loop.

</details>

<details>

<summary>Why bundle skills into personas instead of giving the agent every skill?</summary>

A single agent with every skill would have a very broad system prompt — which degrades LLM performance. Smaller, focused context produces more accurate and reliable output than a large, all-encompassing one. Personas let you load only the skills a task needs.

Access is controlled separately: the scopes attached to the workspace and the ticket decide what the agent can reach, whichever persona it uses.

</details>

<details>

<summary>Can the AI agent assist with compliance evidence collection and audit preparation?</summary>

Yes. [Security Center](marketplace-agents/security-center/README.md) checks your AWS accounts against the SOC 2 Security criteria. It runs point-in-time scans across accounts and regions, monitors for new gaps continuously, and collects SOC 2 evidence from your AWS configuration. An AI agent prepares a fix for each gap, and nothing changes in your account until someone approves it. Gaps can also open Jira tickets and post Slack alerts.

A clean result means clean against Security Center's checks, not that your organization is SOC 2 compliant. SOC 2 also covers people and processes outside AWS. For other frameworks, such as HIPAA, PCI, HITRUST, NIST or FedRAMP, contact the team.

</details>

<details>

<summary>How much work is it to set up and maintain agents and skills?</summary>

Marketplace agents and platform skills are maintained by DuploCloud. An administrator updates a Marketplace agent from **Administration → Marketplace**, and the new version loads in the background. Agents and skills you build yourself are yours to maintain.

Skills encode their logic as explicit, versioned instructions — not trained weights. Updating a skill means editing text, not retraining a model.

If you'd rather not do the setup yourself, a Forward Deployed Engineer onboards your team on Pro and Enterprise plans. See [pricing](https://duplocloud.com/pricing/).

</details>

<details>

<summary>Can we automate our existing runbooks and release processes?</summary>

Yes — this is a direct use case. Documented processes (release checklists, hotfix procedures, incident runbooks) can be converted into skills, which the agent executes step by step with the same guardrails applied to any other task: scoped access, human approval before execution by default, and a full audit trail.

The conversion is straightforward: your runbook becomes a structured skill that the agent follows. On a release trigger, the agent works through the steps, surfaces any exceptions or decisions that require human input, and completes the process. Engineers stay in the loop without needing to run every command themselves.

</details>

<details>

<summary>Which LLMs and providers does DuploCloud support?</summary>

The agent runs on Anthropic's Claude models (Haiku, Sonnet and Opus). In your cloud, it reaches them through AWS Bedrock, Google Vertex AI or Microsoft Foundry in your own account, or through the Anthropic API directly with your own API key. The DevKit can also use your Anthropic API key or an Anthropic-compatible gateway.

Administrators choose which models are allowed, and the default, for the whole platform, a workspace or a project, using LLM Mappings. Users can pick an allowed model for each ticket. See [LLM Models](armor/agents/llm-models.md).

For what data goes to the model provider, see [What data leaves our environment](#what-data-leaves-our-environment-and-is-it-used-to-train-models).

</details>

<details>

<summary>Does my choice of container platform affect the quality of AI output?</summary>

In practice, yes. LLMs perform better against widely adopted, open-standard platforms — such as Kubernetes (EKS, GKE, AKS) — than against proprietary or less common orchestration systems. This is because the volume of public documentation, community discussion, and training data is significantly higher for Kubernetes than for alternatives like ECS.

This doesn't mean proprietary platforms aren't supported — they are. But for complex tasks like troubleshooting, cost optimisation, and infrastructure generation, you'll typically get more accurate and detailed output on Kubernetes-based environments.

</details>

<details>

<summary>What is the Infrastructure Agent?</summary>

The [Infrastructure Agent](marketplace-agents/infrastructure-agent/README.md) provisions and operates cloud infrastructure from end to end. You describe what you want, such as a network, a Kubernetes cluster or a database, and the agent provisions it, reports back and keeps it in step with your request. You can also connect infrastructure you already run.

It uses one resource model for every supported cloud — AWS, Azure and Oracle Cloud today, with GCP coming — from network and cluster baselines down to environments, resource groups and the resources in them. See the [Policy Model](marketplace-agents/infrastructure-agent/policy-model/README.md).

</details>

<details>

<summary>Can we use DuploCloud from Claude Code, Claude Desktop or our IDE?</summary>

Yes, in two ways:

* The [Duplo Claude Plugin](armor/additional-components/duplo-claude-plugin.md) links Claude Code sessions to DuploCloud projects and tickets, so specs and plans are approved on the platform.
* The [DuploCloud MCP server](armor/additional-components/configuring-duplo-mcp-server.md) lets Claude Desktop or Claude Code create tickets and manage workspaces, skills and providers.

</details>

<details>

<summary>Can we work with the agent from Slack?</summary>

Yes. Mention the DuploCloud bot in a connected channel. It creates a ticket with the workspace, agent and scopes you choose, streams progress into the thread, asks for command approval there, and posts the result. See [Slack Integration](armor/additional-components/slack-integration.md).

</details>

## Integration & Tooling

<details>

<summary>Which CI/CD systems does DuploCloud work with?</summary>

Git repositories (GitHub, GitLab and Bitbucket) are connected as [Providers](getting-started/integrating-providers/README.md). For GitHub Actions, the [GitHub CI/CD Workflows](marketplace-agents/github-ci-cd-workflows/README.md) agent starts, approves and follows workflow runs, and explains failures.

Other CI systems, such as Jenkins, aren't covered by a ready-made agent today. You can build one with Agent Studio or the DevKit, or contact the team to scope it. Pipelines can also call the DuploCloud API with [user tokens](armor/access-control/user-tokens.md).

</details>

<details>

<summary>Can we use our existing Terraform, Helm, or other IaC?</summary>

Yes. The [Terraform Agent](marketplace-agents/terraform-agent/README.md) imports your existing Terraform repositories and runs plans and applies against them. Helm and Kubernetes deployments are handled by the agent and skills, and third-party skill packages such as HashiCorp's and Pulumi's can be added. Your existing IaC files, modules and conventions are used as-is — the agent works with your code, not a replacement for it.

The [Infrastructure Agent](marketplace-agents/infrastructure-agent/README.md) is different: it provisions new infrastructure through its own resource model rather than through your Terraform.

</details>

<details>

<summary>Will AI-generated code follow our internal conventions and patterns?</summary>

Yes. Three mechanisms ensure this:

1. **Repository access** — the agent reads your existing code before generating anything new. It infers your naming conventions, module structure and organisational patterns and applies them to new output rather than falling back on generic defaults.
2. **Skills and Agent Memories** — you can explicitly encode your standards (module naming conventions, required tags, resource organisation patterns) as skills or workspace memories, so they apply to every task regardless of who starts it.
3. **Workspace system prompt** — a workspace can carry its own system prompt for every ticket in it.

For Terraform specifically, the agent generates code within your existing directory structure and variable conventions. If the agent is uncertain about a convention, it surfaces the decision in the spec or plan phase for you to confirm before generating any code.

Code review is part of the standard workflow: the ticket shows each file change as a diff alongside the agent's reasoning.

</details>

<details>

<summary>Can proposed infrastructure changes be delivered as a pull request before being applied?</summary>

Yes. For Terraform, the agent edits your code, runs `fmt`, `validate` and `plan`, and then stops. You choose whether to apply, push to the branch, or open a pull request (GitHub, GitLab or Bitbucket). Each of those steps needs your approval. On any ticket, you can also simply ask the agent to open a PR instead of applying. Some agents work only through pull requests: CVE Patch Agent opens PRs and never merges them, and Security Center and DAST deliver their fixes as PRs.

PRs go through your normal review process, so code owners, required reviewers, branch protection and CI checks all apply. With GitOps (Flux, ArgoCD), merging the PR is what triggers the change.

</details>

<details>

<summary>Does DuploCloud support GitOps workflows (Flux, ArgoCD)?</summary>

Yes. The agent can be configured with custom skills for GitOps tools like Flux and ArgoCD. The platform's core model — the agent operating on your Git repositories with scoped access and a full audit trail of proposed changes — maps naturally to GitOps pull-based delivery.

Configured for GitOps, the agent can manage Flux Kustomizations, HelmReleases and GitRepository resources alongside your existing reconciliation workflow. Contact the team to scope a GitOps configuration for your environment.

</details>

<details>

<summary>How does DuploCloud handle Terraform variable management across environments?</summary>

Terraform variable management is addressed at three levels:

1. **System of record** — variables and configuration are backed by your Git repositories. The platform treats your existing repo structure as the source of truth and works within it rather than replacing it.
2. **Scope-based access control** — each environment (dev, staging, production) can be modelled as a separate scope with its own credentials and boundaries. The agent only accesses what the scopes on its ticket allow, preventing cross-environment leakage.
3. **Skills** — Terraform skills encode best practices for module structure, variable organisation and environment promotion patterns, ensuring consistency across environments regardless of which team member or agent is making changes.

</details>

<details>

<summary>Does DuploCloud integrate with project management tools like Jira, Notion, and GitHub?</summary>

Yes. Jira, Notion and GitHub connect as [Providers](getting-started/integrating-providers/README.md), and tools such as [Linear](getting-started/integrating-mcp-servers/linear.md) connect as MCP servers. Within the scope's permissions, the agent can read, create and update Jira issues and Notion pages, and open pull requests on your repositories from a ticket.

A common workflow: a spec lives in Notion, the agent reads it while planning a Project, generates a task breakdown, and creates matching Jira issues. Some agents also open tickets for you — for example, AWS Cost Intelligence and Security Center can create Jira tickets.

</details>

<details>

<summary>We already use Drata or Vanta. Does DuploCloud replace them?</summary>

No — they're complementary. GRC platforms like Drata and Vanta identify compliance gaps and manage the audit workflow. DuploCloud does the technical work to close those gaps: building controls into your infrastructure, remediating findings, and keeping them fixed as your environment evolves.

A common pattern: your GRC platform flags a control as failing; DuploCloud's agent identifies the root cause, proposes a remediation, and executes it after your approval. You can connect Vanta or Drata as a Provider so the agent can read their findings in a ticket.

</details>

## Security & Access

<details>

<summary>Do we need to give DuploCloud full admin access?</summary>

No. You can start with the [DevKit](getting-started/install-the-devkit.md), which runs on your own machine with no access to your environment until you connect a provider.

When you deploy a portal, Cloud Setup needs permission to create its network, cluster, storage and DNS records in your account. It shows you the plan first, and everything it creates stays in your account. See [Cloud Setup](getting-started/installation/README.md).

What agents can touch is set separately, through [Providers](armor/providers/README.md), scopes and [permission sets](armor/access-control/permission-sets.md). You control exactly what the agent can and cannot reach.

</details>

<details>

<summary>Does running the DuploCloud portal in our production account give it access to everything?</summary>

No. Where the portal runs doesn't decide what it can reach. Agents act only through the scopes attached to a workspace and a ticket, and users reach only what their [permission sets](armor/access-control/permission-sets.md) allow. For example, one workspace can have a Kubernetes-only staging scope and no AWS access at all, while another has read-only production access.

A user can belong to several workspaces with different access, such as read-only production and full-access non-production.

</details>

<details>

<summary>How do we control who can do what?</summary>

With role-based access control. A [permission set](armor/access-control/permission-sets.md) is a reusable bundle of allow and deny rules over workspaces and the resources in them, and deny always wins over allow. You attach permission sets to [users](armor/access-control/users.md) directly or through [user groups](armor/access-control/user-groups.md). Administrators have full access. See [Access Control](armor/access-control/README.md).

</details>

<details>

<summary>Do you support single sign-on with Okta, Azure AD or other identity providers?</summary>

Yes. Administrators manage login providers, including Okta and Keycloak, under **Identity Providers**, alongside built-in username and password sign-in. DuploCloud can also sync users and groups from Azure AD or Okta, creating, updating and deactivating accounts to match. See [Azure AD & Okta User Sync](armor/access-control/azure-ad-okta-user-sync.md).

</details>

<details>

<summary>How do you give the agent access to Git?</summary>

Git is connected as a Provider — the same way cloud accounts, Kubernetes and observability tools are:

1. Go to **Administration → Settings → Providers → IT**, open the **Source Control** tab and click **+ Add Provider**.
2. Follow the wizard: provider details, then credentials (for GitHub, a GitHub App or a token), then a scope that defines which repositories it covers.
3. Attach the scope to a workspace, and select it on the tickets that need it.

See [GitHub](getting-started/integrating-providers/github.md), [GitLab](getting-started/integrating-providers/gitlab.md) or [Bitbucket](getting-started/integrating-providers/bitbucket.md) for step-by-step instructions.

</details>

<details>

<summary>Can each engineer use their own cloud identity instead of a shared credential?</summary>

Yes. With [user-level credentials](armor/providers/user-level-credentials.md), any user can override a scope's shared credential with their own — for example their own AWS IAM role or Kubernetes token — from their profile. The override applies only to that user's own messages on tickets. Background work keeps using the shared credential.

</details>

<details>

<summary>How are credentials stored and secured?</summary>

Credentials are stored on Providers in your portal, which runs in your own environment. Scopes bind them to workspaces, and the LLM never sees raw credentials. On top of that:

* Users can replace a shared credential with their own through [user-level credentials](armor/providers/user-level-credentials.md).
* MCP server configurations use `${credential.*}` placeholders, so stored configs never contain secrets. See [Credential Masking for MCP Servers](armor/mcp-servers/credential-masking-for-mcp-servers.md).
* Registered secret values are redacted before they reach the LLM. See [AI Guardrails](armor/access-control/ai-guardrails.md).
* Sensitive fields are masked in the [Audit Trail](armor/helpdesk/audit-trail.md).

</details>

<details>

<summary>Can pipelines or scripts call the DuploCloud API?</summary>

Yes, with [user tokens](armor/access-control/user-tokens.md). Users create API tokens from their profile. Each token is shown only once, expires after 365 days by default, and can be revoked at any time, and administrators can revoke any user's tokens.

</details>

<details>

<summary>What is the audit trail for AI actions?</summary>

There are three complementary layers:

* **Ticket history** — every ticket keeps what the agent was asked to do, what it proposed, what was approved and what was executed, including diffs of file changes.
* **The [Audit Trail](armor/helpdesk/audit-trail.md)** — administrators can search a record of every change made through the API, failed and denied requests, and live-session activity, with the user and a masked payload. It exports to CSV and can be shipped to your own S3, Azure Blob or Google Cloud Storage for long-term retention. Only Administrators and AI Studio Admins can open it.
* **Your cloud's own audit logs** — agent actions go through standard cloud and Kubernetes APIs, so your cloud provider's audit logging records every call, with the identity used and the timestamp, in your account and independent of DuploCloud.

If an incident needs investigating, you can trace through all three: the ticket shows the intent and the approval, the Audit Trail shows who did what in DuploCloud, and your cloud logs show the matching API calls.

</details>

<details>

<summary>How do you protect our environment from the AI agent?</summary>

Several layers apply to every agent action:

1. **Scoped access** — the agent can only use the scopes attached to its workspace and ticket. If a scope doesn't allow an action, the agent can't do it, whatever it's asked.
2. **Approval by default** — every command that isn't covered by an approval rule waits for a person to approve it. MCP tool calls are gated separately.
3. **Rules you control** — administrators decide what can run without asking, using [command policies](armor/access-control/command-policy.md) at the system, workspace or project level and per-ticket rules. Block rules always win.
4. **Access control** — [permission sets](armor/access-control/permission-sets.md) decide which users can use which workspaces and scopes.
5. **Skills as guardrails** — operational standards and safety checks are encoded as explicit, versioned skills.
6. **Audit** — every action is recorded in the ticket and the [Audit Trail](armor/helpdesk/audit-trail.md).

Some agents act on a schedule or trigger, such as Instance Scheduler schedules and SRE Workbench auto-investigation rules — but only within the settings and access an administrator has approved. See [AI Guardrails](armor/access-control/ai-guardrails.md).

</details>

<details>

<summary>Can we block specific commands, or let safe ones run without asking?</summary>

Yes, with [command policies](armor/access-control/command-policy.md). A command policy has an allow list and a block list of patterns, mapped at the system, workspace or project level. Commands matching the allow list run without asking, commands matching the block list are always refused, and block always wins. Anything else waits for a person to approve it. Individual tickets can add their own rules on top.

</details>

<details>

<summary>How are MCP servers secured, and do their tools need approval?</summary>

MCP server configurations use `${credential.<key>}` placeholders that are resolved for each request, so the stored configuration never holds secrets. MCP servers that use OAuth can also be connected and kept authorised. See [Credential Masking for MCP Servers](armor/mcp-servers/credential-masking-for-mcp-servers.md).

Every MCP tool call needs approval unless the ticket's MCP tool permissions auto-approve it. See [MCP Servers](armor/mcp-servers/README.md).

</details>

<details>

<summary>What if a user accidentally pastes credentials or secrets into a prompt?</summary>

Users shouldn't need to put credentials in prompts at all: credentials are managed on Providers and used through scopes, and the LLM never sees them.

As a safety net, secret values registered in the platform are replaced with `[REDACTED]` in both the agent's input and output. You can also turn on your cloud's own guardrails — such as Amazon Bedrock Guardrails, deployed in your account — to filter credentials and other sensitive data. See [AI Guardrails](armor/access-control/ai-guardrails.md).

</details>

<details>

<summary>What compliance certifications does DuploCloud have?</summary>

DuploCloud is SOC 2 certified. Full security documentation is available for procurement review. The platform is used by customers in regulated industries including fintech and healthcare. Contact [support@duplocloud.net](mailto:support@duplocloud.net) for compliance documentation.

</details>

<details>

<summary>Does DuploCloud provide SOC 2 certification or conduct security audits?</summary>

No. DuploCloud isn't an auditor and doesn't issue certifications. It helps you prepare: [Security Center](marketplace-agents/security-center/README.md) finds and fixes SOC 2 Security gaps in AWS and collects the evidence from your configuration. When you're ready for formal attestation, you engage a qualified auditor directly or through your GRC platform. DuploCloud can introduce you to auditors.

For security testing, the free [DAST agent](marketplace-agents/dast/README.md) runs automated scans of your web apps and APIs with OWASP ZAP. It sorts the findings and can open pull requests that fix them. If you need a manual penetration test with a findings report for your auditor, DuploCloud offers one as an Expert Service (see [pricing](https://duplocloud.com/pricing/)).

</details>

<details>

<summary>What data leaves our environment, and is it used to train models?</summary>

Your prompts, the context the agent gathers, and agent outputs go to the LLM provider configured for your deployment. That's AWS Bedrock, Google Vertex AI or Microsoft Foundry in your own cloud account, or the Anthropic API if you configure it directly. Whether the provider may use that data is governed by your agreement with them.

DuploCloud doesn't use your data to train AI models offered to other customers, and claims no ownership of your agents or data (see the [Terms of Service](https://duplocloud.com/legal/terms-of-service)).

What DuploCloud does receive:

* **License check-ins.** An online license contacts the DuploCloud Console at startup and every 6 hours. Air-gapped installs can use an offline license that never does.
* **Usage data.** License IDs, versions, feature usage and error reports. It doesn't include the contents of your agents or data unless you opt into product analytics.

</details>

## Operations & Reliability

<details>

<summary>I left the UI open while DuploCloud was upgraded. Do I need to refresh the page?</summary>

No. The UI checks periodically, and when you return to the tab, whether a new version has been deployed. When it finds one, it shows a **New version available** notice with a **Reload now** button. Click **Reload now**, or dismiss the notice with the ×. If you dismiss it, the UI loads the new version the next time you go to a different page, so text you've typed on the current page isn't lost. If the tab has been in the background for more than an hour, the UI reloads when you return to it, unless you've typed into a text field.

If part of the UI fails to load after an upgrade, it tries once to load the page again. If that fails too, it shows **Couldn't load this page** or **Part of this page couldn't load**. Refresh your browser to fix it.

![The "New version available" notice with a Reload now button, shown at the top of the DuploCloud UI](.gitbook/assets/faqs-the-new-version-available-notice-with-a.png)

</details>

<details>

<summary>Who is responsible for the AI's mistakes, and how do we protect against them?</summary>

Agents act on your behalf, within the access and approvals you set, so your team decides what each agent can reach and which actions need a person's sign-off. The platform is built to make those decisions enforceable: scoped access, approval by default, command policies and a full audit trail. See [How do you protect our environment from the AI agent?](#how-do-you-protect-our-environment-from-the-ai-agent)

If you see the AI behave in a way that concerns you, report it — see [Reporting AI Concerns](reporting-ai-concerns.md).

</details>

<details>

<summary>What happens when the AI agent encounters an error during execution?</summary>

When a command fails, the agent shows you the error and explains what it was trying to do and what it thinks the options are. It doesn't run anything else without your say-so: by default, every command that isn't covered by an approval rule pauses for you to **Approve**, **Reject** or **Ignore**. So any retry or alternative approach waits for your approval.

That default already gives you one-step-at-a-time execution. If you've loosened it for a ticket, with **Approve All** or auto-approval patterns, matching commands run without asking. Tighten the ticket's command permissions again for sensitive work.

For large changes, use a [Project](armor/projects.md). The agent drafts a spec and plan for you to review before any work starts, so missing prerequisites (permissions, dependencies, resources in an unexpected state) surface before execution.

Agents built for risky operations add their own safeguards. For example, [Kubernetes Upgrader](marketplace-agents/kubernetes-upgrade/README.md) runs only the exact plan you approve. It stops before the next step if an add-on is unhealthy. It never rolls back finished steps, so a failed job can be resumed from where it stopped.

</details>

<details>

<summary>Does anything run automatically or on a schedule?</summary>

Yes, for some agents, and only within settings an administrator controls:

* [Instance Scheduler](marketplace-agents/instance-scheduler/README.md) stops and starts instances on the schedules you set.
* [SRE Workbench](marketplace-agents/sre/README.md) rules can start investigations automatically when matching alerts arrive. Commands still follow the alert hub's approval rules.
* [Security Center](marketplace-agents/security-center/README.md) monitors your accounts continuously, read-only. Fixes still need approval.
* [DAST](marketplace-agents/dast/README.md) scans start as soon as someone with permission starts them.

Each agent's **Permissions and Safety** page lists what it does on its own and what needs approval.

</details>

<details>

<summary>Will our team lose visibility or skills if AI handles the day-to-day DevOps work?</summary>

No — the platform is designed to make AI work transparent and inspectable, not to replace your team's understanding.

Every ticket keeps a complete record of what the agent was asked to do, every command it proposed, the approvals, and the outcome — including diffs of file changes. Your engineers can follow every action in detail.

Beyond passive visibility:

* The agent explains its reasoning, or can be asked to, in plain language before each approval step, so your team learns from the work as it happens rather than receiving a black-box result.
* Ticket history keeps every investigation — your team can review how a problem was solved before, or why a particular approach was taken.
* Skills encode operational standards as readable text instructions, not trained model weights — your team can inspect exactly what guardrails govern the agent's behaviour.

By default, your engineers approve every command that isn't pre-approved, so teams that want to validate everything the AI does can do so at the ticket level.

</details>

<details>

<summary>Can the AI agent be trusted to make compliance decisions, or does human judgment still have a role?</summary>

For technically deterministic compliance work — scanning environments for misconfigurations, collecting evidence against a control, verifying that a resource meets a specific policy — the agent performs reliably within its scopes.

For judgment-heavy decisions — interpreting ambiguous regulatory requirements, deciding whether an implementation satisfies a regulator's intent, or navigating evolving frameworks like the EU AI Act or global data privacy laws — human expertise remains essential. The platform is built around this distinction: the agent proposes findings and fixes, and people review and approve before anything is changed.

The practical model: the agent automates evidence collection, continuous monitoring and remediation proposals; people decide what those findings mean and what to do about them.

</details>

<details>

<summary>How do LLM model updates work, and will they affect the agent?</summary>

Your administrators control which models the agent can use. LLM Mappings set the allowed models and the default for the whole platform, a workspace or a project, and users can pick an allowed model per ticket. A new model is only used once it's enabled and allowed in a mapping. See [LLM Models](armor/agents/llm-models.md).

Because skills encode best practices as explicit, versioned instructions, agent behaviour stays consistent as models evolve — the guardrails don't change with the model.

</details>

<details>

<summary>Can we see and cap AI usage and spend?</summary>

Yes. Administrators get a built-in [Analytics](armor/analytics.md) dashboard with ticket volume, cost and quota usage by workspace, user and scope, plus project and user activity. Agent sessions can also be traced in LangFuse.

To cap spend, set [quotas](armor/access-control/quotas.md): daily or monthly limits per ticket, user, workspace or the whole platform. The limit is checked before each message; the message that crosses it still completes.

LLM usage itself is billed by your model provider, in your own cloud account or Anthropic account.

</details>

<details>

<summary>What happens to our data if we stop using DuploCloud?</summary>

Your infrastructure stays in your accounts — Terraform state, Kubernetes manifests and all provisioned cloud resources remain under your control and keep running. The portal itself, including ticket history, runs in your own environment, and the Knowledge Base is a database you provision. The Audit Trail can be shipped to your own storage. DuploCloud does not own or lock in any of the artifacts produced.

</details>

<details>

<summary>How quickly can we revoke DuploCloud's access?</summary>

Immediately. Agents work through the credentials on your Providers, so removing or revoking those credentials in your cloud and Git accounts cuts off access. There are no proprietary access mechanisms that need a support ticket or offboarding process from DuploCloud.

Within the portal, you can also revoke [user tokens](armor/access-control/user-tokens.md), deactivate users or remove them from your identity provider's groups, and delete user-level credentials.

Your infrastructure keeps running normally after revocation. Removing access doesn't disrupt deployed workloads, running pipelines or provisioned cloud resources.

</details>

<details>

<summary>How does DuploCloud help with cloud cost visibility and unexpected cost increases?</summary>

Two Marketplace agents focus on cloud cost:

* [AWS Cost Intelligence](marketplace-agents/aws-cost-intelligence/README.md) is read-only and never changes your AWS account. It gives ready-made views of cost and usage, anomalies, budgets, tag attribution, idle resources and Graviton opportunities, and gathers every saving in one place. A saving counts only once AWS's own daily cost confirms it. It can open tickets in the HelpDesk, Jira or ClickUp.
* [Instance Scheduler](marketplace-agents/instance-scheduler/README.md) stops and starts instances on a schedule, so non-production resources don't run when nobody uses them.

For the cost of DuploCloud's own AI usage, see the [Analytics](armor/analytics.md) dashboard.

</details>

<details>

<summary>How do we report a problem with the AI's behaviour?</summary>

Email [ai-reporting@duplocloud.net](mailto:ai-reporting@duplocloud.net). Anyone can report, and receipt is acknowledged within one business day. See [Reporting AI Concerns](reporting-ai-concerns.md).

</details>

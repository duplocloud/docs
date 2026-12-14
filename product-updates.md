---
description: New features and changes to DuploCloud, newest first.
---

# Product Updates

## v1.0.1 — December 11, 2026

---

**1.** `Enhancement` — [**Okta Sign-In with PKCE**](armor/access-control/identity-providers.md#set-up-a-single-sign-on-provider)

Okta sign-in now works with Okta orgs that require PKCE.
- Sign-in adds a PKCE challenge automatically; there's nothing to configure
- Fixes sign-in for Okta orgs that turn on "Require PKCE as additional verification"
- Portals served over plain HTTP still sign in, without PKCE

Changes in: `Backend` `Frontend`

---

**2.** `Feature` — [**Permissions Boundary on AWS IAM Roles**](getting-started/integrating-providers/amazon-web-services-aws.md#set-a-permissions-boundary-on-duploclouds-iam-roles)

Every IAM role the platform creates in AWS can now carry a permissions boundary you supply.
- Set the boundary policy's ARN once on your AWS provider; a scope can override it
- Covers the roles for resource groups, network flow logs, EKS clusters and node groups, and cluster add-ons
- Leave it unset and roles are created exactly as before

Changes in: `Backend`

---

**3.** `Feature` — [**Backend Active/Standby Mode on 1.0**](getting-started/installation/systems-integrator-installation-guide.md#id-2.10-active-and-standby-backends-across-two-clusters)

Active/standby mode, first released in v0.2.25-hotfix.1, is now part of the 1.0 line.
- v1.0.0 does not include it: if you run it on v0.2.25-hotfix.1, upgrade straight to v1.0.1
- Same setup as before: `backend.activeStandby.enabled`, `/readyz` health checks, shared MongoDB and file store

Changes in: `Backend` `Helm`

---

## v1.0.0 — December 2, 2026

---

**1.** `Feature` — **Rebuilt Agent Marketplace**

The Agent Marketplace has been rebuilt, and the left nav is now grouped by agent.
- Each agent shows its version history and where it will sit in your nav
- Choose an agent's place by dragging it in a nav tree, set separately for AI DevOps and AI Admin
- Agents that are already active, like the Infrastructure Agent, show as active

Changes in: `Frontend` `Backend`

---

**2.** `Feature` — **Agent Setup Wizard**

A new wizard walks you through setting up an agent right after you install it.
- Picks up where the install left off, with a setup prompt and its own nav entry
- A connections kit gathers the providers the agent needs, with a workspace selector

Changes in: `Frontend`

---

**3.** `Feature` — **Agent Dependencies and Paid Add-ons**

Agents can now declare the other agents they depend on, and offer paid add-ons inside the agent.
- Dependencies are shown before you activate
- Add-ons can be bought from within the agent in AI Studio

Changes in: `Backend` `Frontend`

---

**4.** `Feature` — **Activate Agents Through the DuploCloud Console**

Free agents can now be activated through the DuploCloud console, which then returns you to your portal.
- Agent cards show a one-line tagline
- License-limit refusals show who to contact in sales

Changes in: `Frontend` `Backend`

---

**5.** `Feature` — **Contact Us Agent Status**

Agents that are still in a lead-capture stage now show a Contact us link in place of Activate, Purchase, or Install.
- Applies everywhere the agent appears: card, spotlight, recommended list, agent page, and as another agent's dependency
- There's no way to reach checkout for these agents

Changes in: `Frontend` `Backend`

---

**6.** `Feature` — **Automatic Removal of Unlicensed Agents**

When an agent entitlement ends, the agent is now removed from the HelpDesk portal automatically.
- Covers expired, cancelled, payment-failed, and staff-removed entitlements

Changes in: `Helm` `Backend`

---

**7.** `Enhancement` — **Extensions Are Now Agents**

"Extension" is now "Agent" across the portal, Agent Studio, and the platform skills.
- Audit Trail entries show the agent action instead of a generic extension load or delete
- Agent updates appear as an "Agent updated" notice and apply in the background

Changes in: `Frontend` `Backend` `Agent`

---

**8.** `Feature` — [**Get Started Page**](getting-started/install-the-devkit.md#what-happens-on-first-run)

Standalone installs now land on a Get Started page.
- On a DevKit, links to Cloud Setup and to the Terraform and Helm repositories
- Shown whenever only the default agents are installed

Changes in: `Frontend`

---

**9.** `Enhancement` — **Simpler Cloud Setup Agent**

The Cloud Setup Agent is back under Settings, and it installs the 1.0.0 chart by default on AWS, Azure, and GCP.
- The Helm chart version field is now under Advanced, since the default never needs changing
- All three clouds' Terraform now targets the 1.0.0 chart line instead of 0.2.x

Changes in: `Frontend` `Agent`

---

**10.** `Feature` — [**Duplo Login**](armor/access-control/identity-providers.md)

The portal now has built-in username and password sign-in, alongside your identity providers.
- Admins manage login providers, including Okta and Keycloak, from Identity Providers
- Reset Password sits on the Edit User card, and the password rules show the minimum in effect

Changes in: `Backend` `Frontend`

---

**11.** `Feature` — [**OAuth for MCP Servers**](armor/mcp-servers/README.md#require-each-user-to-sign-in-oauth)

MCP servers that use OAuth can now be connected and kept authorized.
- When a server needs authorization, the ticket shows a Connect prompt
- Expired tokens are refreshed without ending the agent's turn
- OAuth settings can be overridden per server

Changes in: `Backend` `Frontend` `Agent`

---

**12.** `Feature` — [**Ask AI Docs Q&A**](getting-started/duplocloud-support-model.md#ask-ai)

Ask questions about DuploCloud docs from the help desk, with files attached.
- Answers come from the current product docs only
- Extensions can open the help desk directly

Changes in: `Backend` `Frontend` `Agent`

---

**13.** `Enhancement` — [**My Tickets and Ticket Renaming**](armor/helpdesk/README.md#renaming-a-ticket)

The ticket list has a My tickets view, and tickets can be renamed.
- My tickets shows the tickets you created
- Edit a ticket's title after it's created

Changes in: `Backend` `Frontend`

---

**14.** `Feature` — [**Kubernetes Explorer**](armor/additional-components/resources.md#kubernetes-resources)

A new Kubernetes explorer lets you browse cluster resources in one place.
- Kubernetes Secret values can be revealed in the details panel's Data section

Changes in: `Frontend` `Backend`

---

**15.** `Enhancement` — **Clone Permission Sets**

Permission sets can be cloned as a starting point for a new one.

Changes in: `Frontend`

---

**16.** `Enhancement` — **Admin Navigation Reorganized**

The admin left nav has been reorganized again, and is wider so long agent names wrap.
- Infra Provisioning is now Infrastructure

Changes in: `Frontend`

---

**17.** `Feature` — **SSH Toggle per Resource Group**

SSH access to EC2 hosts can now be switched on or off for each resource group.

Changes in: `Backend` `Frontend`

---

**18.** `Feature` — **Amazon MQ Configuration Revisions**

View and edit the configuration revisions of Amazon MQ brokers.

Changes in: `Backend` `Frontend`

---

**19.** `Enhancement` — **Agent Settings per Project, Workspace, or System**

Guardrail and memory settings can now be set at the project, workspace, or system level.

Changes in: `Backend`

---

**20.** `Enhancement` — [**Audit Trail Filters and Coverage**](armor/helpdesk/audit-trail.md#search-and-filter-events)

The Audit Trail can now be filtered by HTTP method, and records each request's final status.
- Optional auditing of read (GET) requests
- Each event's details show its request ID, with a copy button

Changes in: `Backend` `Frontend`

---

**21.** `Enhancement` — **Sonnet 5.5 as the Default Agent Model**

New tickets default to Sonnet 5.5, and ticket titles are generated with the ticket's own model provider.

Changes in: `Agent`

---

**22.** `Enhancement` — [**Network Egress Allow-All Option**](armor/access-control/network-egress.md#allow-all-hosts)

A Global-only setting allows all egress while still logging and refusing malformed hosts.

Changes in: `Backend` `Agent`

---

**23.** `Enhancement` — **Security Hardening: 1.0.0**

The release images and the agent runtime are hardened further.
- No patchable critical vulnerabilities remain in the release images
- Credentials and tokens are redacted from logs
- A ticket can no longer see or message another ticket's session, and platform secrets are kept out of the agent's shell

Changes in: `Helm` `Backend` `Agent`

---

**24.** `Enhancement` — **Agent Toolchain Updates**

The agent image now includes git-lfs, Terraform 1.17.1, and the .NET 10 SDK.
- The extension SDK is published to nuget.org

Changes in: `Agent` `Backend`

---

**25.** `Feature` — [**OIDC Trusts for Workloads**](armor/access-control/oidc-trusts.md)

External workloads, such as CI pipelines, can now exchange their own OIDC token for a DuploCloud token, so they don't need long-lived API tokens.
- Admins set up trusts under Access Control, with conditions on which tokens are accepted
- Dry-run a trust before relying on it, and review the tokens it has issued

Changes in: `Backend` `Frontend`

---

## v0.2.25-hotfix.1 — December 3, 2026

---

**1.** `Feature` — [**Backend Active/Standby Mode**](getting-started/installation/systems-integrator-installation-guide.md#id-2.10-active-and-standby-backends-across-two-clusters)

The backend can now run as an active/standby pair across two clusters, for disaster recovery.
- Turn it on with `backend.activeStandby.enabled` in the Helm chart; the standby takes over automatically if the active backend stops
- Point load balancer health checks at `/readyz`, which only the active backend passes
- Both clusters need a shared MongoDB and file store; an in-cluster MongoDB can't be used with this mode

Changes in: `Backend` `Helm`

---

## v0.2.25 — November 20, 2026

---

**1.** `Feature` — **Pin and Roll Back Extensions from the Available Tab**

You can now pin an extension to a specific version, or roll it back, right from the Available tab.
- No separate upgrade flow needed
- Makes it quick to undo a bad upgrade

Changes in: `Frontend` `Backend`

---

**2.** `Enhancement` — **File Uploads for Extension Requirements**

The Requirements field on extension create and edit now accepts file uploads as well as typed text.

Changes in: `Frontend`

---

**3.** `Feature` — [**Network Egress Controls**](armor/access-control/network-egress.md)

Admins can now view and change the agent's network egress settings from Agent Policies.
- The egress allowlist can be configured and inspected; it's no longer a fixed list
- Enforcement is now opt-in, so upgrades don't silently block calls to external APIs or self-hosted tools like Grafana. Deployments that already turned it on keep it on.
- The Agent Policies → Network Egress page shows whether enforcement is currently active

Changes in: `Backend` `Frontend` `Agent`

---

**4.** `Enhancement` — **Audit Trail Usability**

The Audit Trail is easier to browse and investigate.
- Page through more rows instead of a small capped view
- Click a row to open its full details; copy and view full API endpoint values
- Clearer status column

Changes in: `Frontend`

---

**5.** `Enhancement` — [**Shared Reports Show Who Shared Them**](armor/additional-components/reports.md#sharing-a-report-with-other-workspaces)

A report shared from another workspace now shows who shared it and when.
- The recipient's Reports list shows the sharer and the share date under the report name

Changes in: `Backend` `Frontend`

---

**6.** `Feature` — [**Ticket Multi-Select and Bulk Actions**](armor/helpdesk/README.md#changing-several-tickets-at-once)

Tickets can be selected in bulk from the list page.
- Change the status or priority of every selected ticket at once

Changes in: `Frontend`

---

**7.** `Enhancement` — **Ticket Chat Improvements**

Working with the agent in ticket chat is smoother.
- Messages typed while the agent is busy are queued and sent automatically instead of being blocked
- Attach files by dragging and dropping them
- The chat scrolls smoothly as streamed agent responses arrive

Changes in: `Frontend`

---

**8.** `Enhancement` — **Reorganized AI Admin Menu**

The AI Admin menu is regrouped into six top-level groups so related settings are easier to find.
- LLM providers have their own category
- The Version page groups components more clearly and shows their versions more consistently

Changes in: `Frontend`

---

**9.** `Feature` — **Namespace Filtering for Microservices and Kubernetes Resources**

DevOps → Microservices and every Kubernetes resource view can now be filtered by namespace.

Changes in: `Frontend`

---

**10.** `Feature` — [**Manage PermissionSetGroup Membership**](armor/access-control/user-groups.md#managing-a-groups-users)

Admins can now add users to and remove them from a PermissionSetGroup directly.

Changes in: `Backend` `Frontend`

---

**11.** `Enhancement` — **Editable Resource Names**

Resource names can now be changed after creation.

Changes in: `Backend` `Frontend`

---

**12.** `Enhancement` — **Security Hardening: Agent Sandbox**

The sandbox that runs agent and skill commands is more tightly isolated.
- Restricted outbound network access, and secrets are no longer exposed through environment variables
- Workspace-level agent memories are isolated at the filesystem level
- CLI configuration can no longer be viewed or modified by the user or agent

Changes in: `Agent`

---

**13.** `Enhancement` — **Security Hardening: Credentials and Access Control**

Several paths that could expose credentials or allow unintended access are closed.
- RDS and ElastiCache responses now mask master passwords and auth tokens
- Ticket titles are sanitized against script injection
- Just-in-time Kubernetes access requests now go through the same access-control check as other endpoints

Changes in: `Backend` `Frontend` `Agent`

---

**14.** `Enhancement` — **Security Hardening: Container Images**

The HelpDesk images clear their fixable critical and high vulnerabilities.
- HelpDesk MongoDB moves to a hardened MongoDB 8 image; existing data is migrated during the upgrade
- The portal runs on nginx 1.30.7
- 20 critical vulnerabilities patched across the default image set; the rest wait on upstream fixes

Changes in: `Helm`

---

**15.** `Enhancement` — [**Faceted Filter Counts on the Ticket List**](armor/helpdesk/README.md#filtering-and-searching)

The counts next to each ticket filter now reflect the other filters you've applied, so you can see how many tickets each choice would return.

Changes in: `Backend` `Frontend`

---

**16.** `Enhancement` — **Google Sign-In Through the OAuth Relay**

Google sign-in can now go through DuploCloud's shared OAuth relay, ahead of Google's December 21, 2026 client-restriction deadline.
- Switched on with system settings

Changes in: `Backend`

---

## v0.2.24-hotfix.3 — November 5, 2026

---

Bug-fix and security release. Admins can now set the allowed SSO proxy redirect URLs from workspace or system settings ([how](armor/settings.md#allowed-sign-in-proxies-sso-proxy-label)). That unblocks login for deployments with a proxy in front of their SSO provider. This release also patches the MongoDB images against CVE-2026-111497 (existing data untouched) and restores terminal commands that rely on `script`.

---

## v0.2.24-hotfix.2 — November 1, 2026

---

Security release: patches an actively exploited vulnerability (CVE-2026-111497) in the Brotli library bundled with the HelpDesk images. No functional changes.

---

## v0.2.24-hotfix.1 — October 26, 2026

---

**1.** `Feature` — **Whitelabel the Portal**

Branding, links, and menus are now configurable through custom config, so a deployment can rebrand the portal without a code change.
- Brand name, labels, documentation and other links, favicons, splash logo, and the web manifest can all be set
- Help menu items can be hidden, relabeled, or re-pointed; AI Studio sidebar items can be hidden
- AI sidebar menu order is configurable through config and extensions

Changes in: `Backend` `Frontend`

---

**2.** `Enhancement` — **Platform-Integrated UI Redesign**

Platform-Integrated now supports the new UI redesign.

Changes in: `Frontend`

---

**3.** `Feature` — **AI Disclosure on Extension-Created Tickets**

Extension forms that create a ticket now show a "This Platform uses AI" disclosure.

Changes in: `Frontend`

---

**4.** `Enhancement` — **Agent Multi-Replica Support**

The agent runtime can now run with multiple replicas; a stop request reaches the specific pod handling that conversation instead of any replica.

Changes in: `Agent`

---

**5.** `Enhancement` — **Extension Description Character Limit Increased**

Extension descriptions can now be up to 50,000 characters.

Changes in: `Frontend`

---

**6.** `Enhancement` — **Security Hardening: Terminal Image**

The in-ticket terminal now runs on a hardened base image, clearing the critical and high vulnerabilities previously flagged in it.

Changes in: `Helm`

---

## v0.2.24 — October 14, 2026

---

**1.** `Feature` — **Knowledge Base Sharing Across Workspaces**

A knowledge base can now be shared with other workspaces from a dedicated Shared Workspaces tab.
- Grant read access to a knowledge base per workspace
- Shared knowledge bases appear in the receiving workspace without re-uploading documents

Changes in: `Frontend`

---

**2.** `Enhancement` — **Attach a New Scope While Writing a Prompt**

A new scope can be created from inside the Attach Scope modal, so prompt snippets can reference a scope that didn't exist a moment ago without leaving the editor.

Changes in: `Frontend`

---

**3.** `Enhancement` — **Namespace Filter on Environment Kubernetes Lists**

Kubernetes resource lists in an environment can be narrowed to a single namespace.
- Applies across the Kubernetes resource types shown in an environment
- Reduces noise in clusters that host many namespaces

Changes in: `Frontend`

---

**4.** `Enhancement` — **Missing ALB Controller Warning**

A banner now warns when an environment's cluster has no AWS Load Balancer Controller, so ingress resources that depend on it don't fail silently.

Changes in: `Frontend`

---

**5.** `Enhancement` — [**Permission Set Group Membership Management**](armor/access-control/user-groups.md#managing-a-groups-users)

Users can be added to and removed from a permission set group directly on the group's Users tab, and in integrated mode users can be mapped to a permission set from the user form.

Changes in: `Frontend`

---

## v0.2.23 — October 9, 2026

---

**1.** `Enhancement` — **Selection-First MCP Tool Approval**

MCP tool permissions were reworked around selecting tools first.
- Browse tools by server with per-server drill-down
- Replaces the previous flat approval list

Changes in: `Frontend`

---

**2.** `Feature` — **RDS Subnet Group Selection**

A DB subnet group can be chosen when creating an RDS instance.

Changes in: `Frontend`

---

**3.** `Enhancement` — **Dashboard Creation and Inspection**

AI Dashboards gained multi-scope creation and definition viewing.
- Select multiple scopes when creating a dashboard
- View the underlying YAML definition

Changes in: `Frontend`

---

**4.** `Enhancement` — **Create Tickets Without a Spec**

Tickets can now be created in a project without a spec.

Changes in: `Frontend`

---

**5.** `Enhancement` — **Agent Memory Enabled by Default**

Agent memory is now on by default rather than requiring opt-in per agent.

Changes in: `Frontend`

---

**6.** `Enhancement` — **Product Analytics Made Opt-In**

Mixpanel product analytics now requires explicit consent rather than being on by default.

Changes in: `Frontend`

---

**7.** `Enhancement` — **Provider Editing via Partial Update**

Editing a provider now sends a partial update instead of a full replacement, preserving fields not being changed.

Changes in: `Frontend`

---

**8.** `Feature` — **Extension Studio Deprovisioning**

Extensions can be deprovisioned from Extension Studio, alongside general Studio improvements.

Changes in: `Frontend`

---

**9.** `Feature` — **Extension Data Collection in HelpDesk**

HelpDesk collectors now gather extension data as part of diagnostics.

Changes in: `Helm`

---

**10.** `Enhancement` — **Live Agent Message Timestamps**

Agent messages are stamped at response completion, so timestamps reflect when the response finished rather than when it started.

Changes in: `Frontend`

---

**11.** `Feature` — **Knowledge Base**

Documents can be uploaded into a knowledge base that agents search when answering, so responses draw on your own documentation rather than general knowledge alone.
- Upload PDF, Office, HTML and text documents; large files (up to 2 GB) are ingested in the background
- Agents search the knowledge base automatically during a conversation
- Knowledge bases are managed per workspace from AI Admin

Changes in: `Agent` `Backend` `Frontend`

---

**12.** `Feature` — **Self-Service Audit Log Search**

Audit logs can now be searched directly in AI Studio instead of requesting them from support.
- Filter by user, action, status, and date range
- Export results to CSV
- Available to workspace admins

Changes in: `Backend` `Frontend`

---

**13.** `Feature` — **Workspace Files**

Files stored in a workspace can now be browsed directly in AI Studio.
- View workspace files without downloading them first
- Read-only access for users without edit permissions

Changes in: `Backend` `Frontend`

---

**14.** `Feature` — **AWS SQS Dead Letter Queue Support**

SQS queues can now be configured with a dead-letter queue for messages that fail processing.

Changes in: `Backend` `Frontend`

---

**15.** `Feature` — **Azure Key Vault Certificate Selection for Ingress**

When configuring SSL on an Azure Application Gateway ingress, a certificate can now be selected from Key Vault by name instead of entering it manually.

Changes in: `Backend` `Frontend`

---

**16.** `Enhancement` — **SSO Configuration via Environment Variables**

SSO behavior, previously hardcoded, can now be controlled per deployment through environment variables or app settings.

Changes in: `Backend`

---

**17.** `Feature` — **AI Studio License Tab**

A License tab in AI Studio shows the current license and its usage.

Changes in: `Frontend`

---

**18.** `Feature` — [**LangFuse Observability Session Search**](armor/analytics.md#langfuse-sessions)

Agent conversation sessions can now be searched and inspected directly from the observability dashboard, backed by LangFuse.

Changes in: `Agent` `Backend` `Frontend`

---

**19.** `Feature` — **Agent Ask Human Tool**

The agent can now ask a clarifying question mid-task instead of guessing, with support for multiple questions at once, a free-text answer, and resuming cleanly if the question times out waiting for a reply.

Changes in: `Agent`

---

**20.** `Feature` — **Billing Dashboard and Admin Settings**

A billing dashboard and admin settings give workspace admins visibility into usage and cost.

Changes in: `Backend` `Frontend`

---

## v0.2.21 — September 2, 2026

---

**1.** `Feature` — **Angular 22 Upgrade with Runtime Extension Loading**

The platform moved to Angular 22 with Native Federation, so extensions load at runtime instead of requiring a rebuild.
- Extensions can be added and loaded without redeploying the portal
- Faster page loads and smaller bundles across AI Studio
- Includes a migration guide for teams with in-flight extension work

Changes in: `Frontend`

---

**2.** `Feature` — **Per-Ticket MCP Tool Approval**

Approval requirements for MCP tool calls can be set on an individual ticket.
- Override the workspace default for a single ticket
- Streamed commands preselect the default approval action

Changes in: `Frontend`

---

**3.** `Feature` — **PPTX and DOCX Preview in AI Studio**

PowerPoint and Word documents preview inline in Chat and Files without downloading.

Changes in: `Frontend`

---

**4.** `Enhancement` — **Navigation Visibility Controls**

Administrators can control which navigation elements users see.
- Settings to hide navbar icons and the workspace selector
- Configurable AI menu and tenant switcher visibility
- Security nested under Analytics in the AI Suite and AI Admin menus

Changes in: `Frontend`

---

**5.** `Feature` — **RDS Performance Insights**

Performance Insights can be enabled on RDS clusters and instances for deeper query-level monitoring.

Changes in: `Frontend`

---

**6.** `Feature` — **Resource Group Tags and Metadata**

Resource groups can carry user-defined tags and metadata.
- User-defined tags on resource groups
- Metadata in the add/edit form, with a dedicated tab to manage it

Changes in: `Frontend`

---

**7.** `Enhancement` — **Resource Deletion Safeguards**

Destructive actions are harder to trigger accidentally.
- Delete removed from resource views in favour of Deprovision
- Deprovision and Delete disabled when delete protection is enabled
- Deprovisioning an imported network asks for confirmation

Changes in: `Frontend`

---

**8.** `Feature` — **AWS Provider Session Token Support**

An optional Session Token field was added to AWS provider credentials, supporting temporary credentials.

Changes in: `Frontend`

---

**9.** `Feature` — **Extension Studio Loading and Validation**

Extension management gained a load action and better validation.
- Load Extension action in the Extension Studio UI
- Extension name validation no longer throws on invalid input

Changes in: `Frontend`

---

**10.** `Enhancement` — **Optional Scope on Ticket Creation**

Scope selection is now optional rather than required when creating a ticket.

Changes in: `Frontend`

---

**11.** `Feature` — **Claude Sonnet 5 and Opus 5 Availability**

The newest Claude models can be subscribed in any region.

Changes in: `Helm`

---

**12.** `Enhancement` — **Deployment Configuration Options**

Two options were added for self-hosted installations.
- Optional custom branding via a ConfigMap mounted into the frontend
- JWT shared secrets auto-generated instead of requiring manual setup

Changes in: `Helm`

---

## v0.2.20 — August 7, 2026

---

**1.** `Feature` — **RDS io2 Storage Support**

RDS instances can use io2 provisioned-IOPS storage for high-performance workloads.

Changes in: `Frontend`

---

## v0.2.18 — July 28, 2026

---

**1.** `Feature` — [**User-Level Cloud Credentials**](armor/providers/user-level-credentials.md)

Individual users can now hold their own scoped cloud credentials rather than sharing team-level credentials, including secure materialization into agent sandboxes.

Changes in: `Agent` `Backend` `Frontend`

---

**2.** `Feature` — [**LLM Model Registry & Configurable Model Mapping**](armor/agents/llm-models.md)

Model access is now governed by a central registry with an allow-list and resolution order (Project → Workspace → Platform), including SDK-aware pairing and first-deploy seeding.
- User-configurable model selection in AI Studio
- GCP Vertex model seeding alongside existing providers

Changes in: `Backend` `Frontend`

---

**3.** `Feature` — [**GCP Vertex AI Support**](armor/agents/gcp-vertex-ai-support.md)

The agent runtime can now run against GCP Vertex AI in addition to existing providers, with GCP partner attribution wired through the CLI/SDK calls.

Changes in: `Agent` `Backend`

---

**4.** `Feature` — [**Slash-Command Skill Picker**](armor/skills/README.md#referencing-a-skill-with-the-slash-picker)

Users can now browse and invoke skills via a "/" command picker in chat and ticket creation, including interactive skill browsing.

Changes in: `Agent` `Frontend`

---

**5.** `Feature` — [**Workspace Memory Management**](armor/agents/agent-memories.md)

Agent memory is now configurable per workspace and per ticket.
- Admin page to view, edit, add, and delete agent memory files
- Per-ticket opt-out toggle for workspace memory
- Config precedence resolver (project/workspace > env > system)

Changes in: `Agent` `Backend` `Frontend`

---

**6.** `Feature` — [**Human-in-the-Loop Approval for MCP Tool Calls**](armor/access-control/ai-guardrails.md#mcp-tool-call-approval)

External MCP tool calls now route through a user approval gate before executing, with durable approval UI that survives across turns.
- Approval/result UI surfaced directly in chat
- Silent approve/reject decisions honored without re-prompting
- Pending approvals can time out gracefully without losing turn context

Changes in: `Agent` `Frontend`

---

**7.** `Feature` — [**Portal Notification Providers (incl. SMTP)**](armor/additional-components/notifications.md)

Admins can now configure notification providers, including SMTP, and manage portal notification settings.

Changes in: `Backend` `Frontend`

---

**8.** `Feature` — [**AI Suite System Settings & Global Secrets**](armor/settings.md)

A new admin surface for platform- and workspace-scoped system settings, plus a global, platform-wide secrets scope.

Changes in: `Backend` `Frontend`

---

**9.** `Feature` — **Configurable UI Theming**

AI Studio's look can now be customized via CSS custom properties instead of a fixed theme.

Changes in: `Frontend`

---

**10.** `Feature` — [**Workspace-Level Custom Instructions**](armor/workspaces.md#setting-a-system-prompt)

Workspaces can now define custom instructions that are injected into the agent's system prompt, distinct from persisted workspace memory files.

Changes in: `Agent`

---

**11.** `Feature` — [**Project-Level Context for Tickets**](armor/projects.md)

Tickets can now carry Project-level context in addition to Workspace, giving agents access to project-scoped configuration alongside workspace and platform settings.

Changes in: `Agent` `Backend`

---

**12.** `Enhancement` — **Security Hardening — Auth, Access & Data**

A broad round of security improvements across the platform.
- JWT tokens are now revoked on logout, role change, and account deactivation
- OAuth redirect URIs are validated against an allow-list to prevent open-redirect/token exfiltration
- Fixed a cross-tenant IDOR issue on resource metadata and user credentials, and sanitized ticket title/description HTML input
- Credential secrets are now masked in admin read paths and the Edit Credential dialog

Changes in: `Agent` `Backend` `Frontend`

---

**13.** `Enhancement` — **Agent Runtime Hardening & Reliability**

The agent execution sandbox and runtime got a reliability and security pass.
- Agent now runs as a non-root user (uid 1001) in a capless sandbox
- New /health/inflight endpoint enables graceful draining during rolling deploys
- New /version endpoint exposes build provenance

Changes in: `Agent` `Backend`

---

**14.** `Feature` — **Azure AD User Sync**

User accounts can now be synced in from Azure AD instead of manual provisioning.

Changes in: `Backend` `Frontend`

---

**15.** `Feature` — **AWS MSK (Kafka) Support**

Managed Streaming for Kafka clusters can now be provisioned and managed from the platform.

Changes in: `Backend` `Frontend`

---

**16.** `Feature` — **AWS SQS Queue Management**

SQS queues are now a fully manageable resource, including encryption configuration.

Changes in: `Backend` `Frontend`

---

**17.** `Feature` — **AWS SNS Topic Management**

SNS topics can now be created and managed directly from the platform.

Changes in: `Backend` `Frontend`

---

**18.** `Feature` — **AWS EventBridge Rule Management**

EventBridge rules and their targets are now manageable, with targets handled through dedicated endpoints rather than being tied to the rule record.

Changes in: `Backend` `Frontend`

---

**19.** `Feature` — **AWS ECR Repository Support**

ECR repositories are now a manageable resource under Storage.

Changes in: `Backend` `Frontend`

---

**20.** `Feature` — **AWS SSM Parameter Store Support**

SSM Parameters, including SecureString values, can now be created and managed from the platform.

Changes in: `Backend` `Frontend`

---

**21.** `Feature` — **Expanded RDS Management**

RDS instances and clusters gained several operational capabilities.
- On-demand snapshot creation with a dedicated Snapshots tab (instance and cluster)
- Storage autoscaling, Secrets Manager integration, and CloudWatch log exports
- IOPS configuration support for io1/io2/gp3 storage types

Changes in: `Backend` `Frontend`

---

**22.** `Feature` — **EC2 Hosts as a Managed Resource**

EC2 hosts can now be added, viewed, and managed as environment resources.

Changes in: `Backend` `Frontend`

---

**23.** `Feature` — **Kubernetes Horizontal Pod Autoscaler (HPA) Management**

HPA resources can now be created and managed directly from the UI, with validation for External HPA resource requests.

Changes in: `Frontend`

---

**24.** `Feature` — **Imported (Existing) Cluster Support**

Customers can now bring an existing Kubernetes cluster into the platform rather than only provisioning new ones.

Changes in: `Backend` `Frontend`

---

**25.** `Feature` — **Azure Kubernetes Cluster Support**

Azure-hosted Kubernetes clusters are now supported alongside AWS.

Changes in: `Backend` `Frontend`

---

**26.** `Feature` — **AWS S3 Bucket Management**

S3 buckets are now a manageable resource type, including region selection at creation time.

Changes in: `Backend` `Frontend`

---

**27.** `Feature` — **AWS Lambda Enhancements (Layers, DLQ, Runtime Config)**

Lambda function management was extended with layers, dead-letter queue configuration, and additional runtime endpoints.

Changes in: `Backend` `Frontend`

---

**28.** `Feature` — **Cloud Resource Groups Without a Kubernetes Cluster**

Cloud-based Resource Groups no longer require a Kubernetes cluster, letting customers use cloud-only resources without provisioning K8s.

Changes in: `Backend` `Frontend`

---

**29.** `Feature` — **Customer-Managed KMS Key (CMK) Support**

Customer-managed KMS keys are now supported and validated across cluster and RDS resource creation.
- CMK support for secondary clusters
- KMS key field now conditionally shown based on RDS storage encryption settings
- Centralized KMS key validation patterns across forms

Changes in: `Backend` `Frontend`

---

**30.** `Feature` — **PVC (Persistent Volume Claim) Management**

Persistent Volume Claims gained edit support and better status visibility.
- PVCs can now be edited directly in AI Studio
- Storage size validation on PVC forms
- PVC badge now reflects live Kubernetes phase instead of DuploCloud's cached status

Changes in: `Backend` `Frontend`

---

**31.** `Feature` — [**HelpDesk Audit Trail**](armor/helpdesk/audit-trail.md)

All HelpDesk activity is now captured in a pluggable, configurable audit log.
- Audit sinks support S3, local file, and console output
- Sensitive fields are automatically masked in audit records
- Captures auth failures (401/403/404/405) and always logs even when an action throws

Changes in: `Backend`

---

**32.** `Feature` — [**Platform Analytics Dashboard & Observability**](armor/analytics.md)

A comprehensive analytics dashboard was added to AI Studio, backed by LangFuse tracing in the agent runtime.
- Observability iframe with LangFuse configuration and a settings deep-link
- Agent traces enriched with helpdesk/ticket context
- User last-login tracking on auth endpoints

Changes in: `Agent` `Backend` `Frontend`

---

**33.** `Feature` — **Kubernetes Ingress Support**

Kubernetes Ingress resources, including ingress groups, are now manageable from the platform.

Changes in: `Backend` `Frontend`

---

## v0.2.17 — June 17, 2026

---

**1.** `Feature` — [**Command Policy Admin**](armor/access-control/command-policy.md)

Admins can now define command policies that are enforced during chat/ticket execution.

Changes in: `Backend` `Frontend`

---

**2.** `Feature` — **Group Chat Mode for Multi-Party Conversations**

The agent's group-chat handling was generalized to all multi-party origins (e.g. Slack channels, Teams groups), not just direct messages.

Changes in: `Agent`

---

**3.** `Feature` — **AWS Just-in-Time (JIT) Access for Resource Groups**

Users can now obtain temporary, scoped AWS access tied to a Resource Group instead of standing credentials.
- Assume-role and federation-URL primitives scoped to the resource group
- Read-only access enforcement option
- Chained credentials support for nested scopes

Changes in: `Backend` `Frontend`

---

## v0.2.16 — June 11, 2026

---

**1.** `Feature` — **Slack Message Batching & Silence Detection**

The agent now batches related Slack messages and detects conversational silence to respond more naturally instead of reacting to every message individually.

Changes in: `Agent`

---

## v0.2.15 — June 11, 2026

---

**1.** `Feature` — **AWS EFS Support**

Elastic File System is now a manageable resource type within environments.

Changes in: `Backend` `Frontend`

---

## v0.2.14 — June 10, 2026

---

**1.** `Feature` — **Okta User Sync**

User accounts can now be synced in from Okta instead of manual provisioning.

Changes in: `Backend` `Frontend`

---

**2.** `Feature` — **Terraform-Managed Environments (Infrastructure as Code)**

Environments can now be defined, planned, and applied as Terraform modules directly from the platform, with git-diff visibility before changes go live.
- Full TfDeployment/TfEnvironment/TfState lifecycle with independent plan and apply flows
- Live git-diff view of pending infrastructure changes before applying
- Multi-provider support, including the DuploCloud Terraform provider and GitLab

Changes in: `Backend` `Frontend`

---

## May 2026

---

**1.** `Feature` — [**LLM Cost & Usage Quota Controls**](armor/access-control/quotas.md)

A full quota enforcement system now governs LLM/agent usage costs, checked before every LLM call.
- Six enforcement cases: workspace, per-user, per-ticket, and platform-wide caps with configurable defaults
- Per-turn usage recording for auditing and reporting
- Quotas can now map to multiple workspaces at once, with an admin UI for configuring and viewing limits

Changes in: `Backend` `Frontend`

---

**2.** `Feature` — [**Direct Anthropic API Support**](armor/agents/direct-anthropic-api-support.md)

The agent can now call the Anthropic API directly as a model provider, alongside existing Bedrock/Vertex routes.

Changes in: `Agent`

---

**3.** `Feature` — [**AWS Bedrock Guardrails Support**](armor/access-control/ai-guardrails.md#aws-bedrock-guardrails)

Bedrock-backed agent runs can now be configured with AWS Bedrock Guardrails for content/safety filtering.

Changes in: `Agent`

---

**4.** `Feature` — [**Context Compaction for Long-Running Conversations**](armor/tickets.md#long-conversations-and-context-compaction)

Long conversations are now automatically compacted to stay within context limits, with live status feedback in chat.
- Automatic detection of when a conversation needs compaction
- Streaming status updates while compaction runs
- Chat UI shows status and disables controls during compaction

Changes in: `Agent` `Frontend`

---

**5.** `Feature` — **Workspace-Level Auto-Memory (initial release)**

Workspaces can now automatically persist agent memory by default — the foundation for the later Workspace Memory admin tooling shipped in July.

Changes in: `Agent`

---

**6.** `Feature` — [**MCP Server Credential References**](armor/mcp-servers/credential-masking-for-mcp-servers.md)

MCP servers can now be configured with credential placeholders/references instead of hardcoded values.

Changes in: `Agent`

---

**7.** `Feature` — [**Live File Diff Streaming**](armor/tickets.md#live-file-diffs)

When the agent writes or edits a file, a live diff now streams to chat instead of only a final summary.

Changes in: `Agent`

---

**8.** `Feature` — [**Prompt Suggestions & Templates for Workspaces**](armor/agents/README.md#prompt-suggestions-and-templates-on-the-ticket-screen)

Admins can now configure suggested prompts and templates at the workspace level to guide ticket creation.

Changes in: `Frontend`

---

**9.** `Feature` — [**Shareable Links for Analytics Reports**](armor/additional-components/reports.md#sharing-a-report)

Reports in Analytics > Reports can now be shared via a direct link that opens straight to the report's preview, instead of the recipient having to navigate and search for it manually. The recipient still needs to be logged in with access to the workspace the report belongs to — this is an in-app deep link, not a public link.

Changes in: `Frontend`

---

**10.** `Feature` — **Network Baseline v2**

Network Baseline (compliance network-configuration snapshots) was reworked into a v2 model across backend and UI.

Changes in: `Backend` `Frontend`

---

**11.** `Feature` — **AWS Lambda Support (initial)**

Lambda functions became a manageable resource type this month — later extended with layers/DLQ/runtime config in July.

Changes in: `Backend` `Frontend`

---

**12.** `Feature` — **AWS S3 Tables Support**

AWS S3 Tables are now a supported, inventoried resource with console access.

Changes in: `Frontend`

---

**13.** `Feature` — **AWS Glue UI Support**

AWS Glue jobs/connections are now manageable through the UI.

Changes in: `Frontend`

---

**14.** `Feature` — **RDS Blue/Green Deployment Support**

RDS Blue/Green deployments (zero-downtime major-version upgrades) are now visible and manageable in the UI.

Changes in: `Frontend`

---

## April 21–28, 2026

---

**1.** `Feature` — **MCP Raw Config Support**

Users can now provide a fully custom raw JSON MCP server configuration, unlocking support for any MCP server regardless of transport type.
- Supports HTTP, SSE, and Raw config types — selectable when adding or editing an MCP server
- Raw mode provides a JSON editor directly in the UI for pasting full server config
- Existing HTTP/SSE connections are unaffected

Changes in: `Backend` `Frontend` `Agent`

---

**2.** `Feature` — **GitLab CLI Integration**

The AI agent can now authenticate to GitLab and run `glab` commands, mirroring the existing GitHub integration.
- Supports both GitLab SaaS and self-managed instances
- Credentials are scoped per session and cleaned up automatically when the session ends
- Multiple GitLab hosts can be configured via workspace scopes

Changes in: `Agent`

---

**3.** `Feature` — **ASG Multiple Instance Types**

Auto Scaling Groups can now be configured with mixed instance policies for better cost and availability control.
- Choose multiple instance types or define requirements by vCPU and memory range
- Control the split between on-demand and spot capacity in the advanced settings
- Existing single-instance ASG configurations continue to work without changes

Changes in: `Frontend`

---

**4.** `Feature` — **Slack Integration Management for Tickets**

Service Desk tickets can now be linked to a Slack channel and thread directly from the ticket panel.
- View and update the Slack channel and thread associated with any ticket
- Copy a ready-made association command to link an existing Slack thread
- Connection status is visible at a glance from within the ticket management panel

Changes in: `Frontend`

---

**5.** `Feature` — **Agent Sandbox Enhancements**

Agents can now access workspace and project directories automatically, and run Python-based MCP servers out of the box.
- Workspace and project folders are mounted into the agent sandbox based on the platform context — no manual path configuration needed
- Python MCP servers using the `uvx` pattern (e.g. `uvx mcp-grafana`) are now supported
- The sandbox can be disabled via environment variable for deployments that require it

Changes in: `Agent`

---

## April 7–14, 2026

---

**1.** `Feature` — [**Cross-Workspace Report Sharing**](armor/additional-components/reports.md#sharing-a-report-with-other-workspaces)

Share AI reports with other workspaces directly from the report menu.
- Reports can be shared with one or more workspaces via a multi-select dialog; shared reports appear in recipient workspaces with a clear indicator
- Recipients can remove themselves without contacting the report owner

Changes in: `Backend` `Frontend`

---

**2.** `Feature` — **Workspace & Project Secrets Management**

Sensitive credentials can now be stored securely at the workspace, project, and ticket level.
- Secrets are encrypted at rest using AES-256
- UI provides dedicated modals for managing secrets across workspaces, projects, and service desk tickets

Changes in: `Backend` `Frontend`

---

**3.** `Feature` — **Dashboard Categories & Templates**

AI dashboards are now organized into categories with tabbed navigation and publish controls.
- Dashboards grouped under categories and navigated as tabs with configurable per-dashboard timeouts
- Templates support a publish/unpublish workflow; admins can promote templates as global
- Drag-and-drop support for dashboard organization, with YAML editing and link/investigation views

Changes in: `Backend` `Frontend`

---

**4.** `Feature` — **Provider Credential Encryption & Custom Fields**

Provider credentials are now encrypted at rest and support structured, typed custom field definitions.
- Supports arbitrary custom key-value fields with types: string, secret, certificate, and more
- UI provides a scrollable modal for managing structured credentials with inline editing

Changes in: `Backend` `Frontend`

---

**5.** `Feature` — **Private Git Repository Skills**

AI skills can now be loaded directly from private Git repositories.
- Skills support a new Private Git Repository format type with configurable org, repo, branch, and folder path
- Admin UI includes a Git repository configuration form within the Add/Edit skill workflow

Changes in: `Backend` `Frontend`

---

**6.** `Feature` — **Slack Integration**

The AI agent can now receive and respond to messages from Slack.
- Messages from Slack are processed with Slack-specific instructions
- The agent can choose to stay silent on Slack when appropriate

Changes in: `Agent`

---

**7.** `Feature` — **Azure AI Foundry Support**

The AI agent can now connect to Azure AI Foundry as a backend with support for multiple Azure scopes.
- Agents on Azure infrastructure can use Azure AI Foundry as the AI provider
- Multiple Azure scopes supported per agent configuration

Changes in: `Agent`

---

**8.** `Enhancement` — **Bulk Ticket Creation Redesign**

Creating multiple AI tickets at once is now faster and more configurable.
- New split-pane layout separates task selection from per-task configuration (persona, skills, permissions)
- "Apply to checked" batch mode lets you configure multiple tasks at once
- Tickets auto-trigger AI execution immediately upon creation

Changes in: `Frontend`

---

**9.** `Enhancement` — **Prompt Suggestion Auto-Submit**

Clicking a prompt suggestion now immediately submits the request when a scope is active.
- Suggestions auto-submit when a scope is already selected, removing an extra click
- If no scope is selected, the scope dropdown highlights with an inline error message

Changes in: `Frontend`

---

**10.** `Enhancement` — **Persona Skills Provisioning**

Skills defined on personas are now included when provisioning agent skills.
- Persona-level skills merged into the main skills list before provisioning
- Duplicates deduplicated to prevent double-provisioning

Changes in: `Agent`

---

**11.** `Enhancement` — **Optional Credentials in Scope**

Credentials are no longer required for all scope types — only where they are necessary.
- Cloud, Kubernetes, and Source Control provider types still require credentials
- Other provider types can be scoped without credentials, reducing configuration friction

Changes in: `Backend`

---

**12.** `Enhancement` — **Azure AKS Credential Types**

Azure AKS clusters can now be configured with Service Principal or Managed Identity authentication.
- Two new credential types added: Service Principal and Managed Identity

Changes in: `Frontend`

---

## March 31–April 7, 2026

---

**1.** `Enhancement` — **Keycloak SSO Login**

Enterprises using Keycloak can now log into the AI helpdesk with their existing credentials.
- Keycloak added as a supported identity provider alongside Microsoft SSO
- Extra Keycloak parameters (realm, client ID, etc.) configurable via Helm

Changes in: `Backend`

---

**2.** `Enhancement` — **Configurable Google Login**

Admins can now disable Google login entirely, giving tighter control over which authentication methods are available for your deployment.
- Google login can be turned off independently per deployment
- Useful for enterprises that require SSO-only access policies

Changes in: `Backend`

---

**3.** `Feature` — **Azure Deployment Support**

The AI helpdesk can now be deployed on Azure infrastructure, expanding support beyond AWS.
- Azure-specific credential and configuration handling added to the backend
- Service Principal and Managed Identity authentication supported for AKS

Changes in: `Backend`

---

**4.** `Feature` — **Agent Dashboard Integration**

Agent activity now feeds directly into dashboard metrics, giving a live view of what agents are doing across your workspaces.
- Dashboard and agent views are more tightly integrated
- Supports ticket and link views within dashboard panels

Changes in: `Backend` `Frontend`

---

**5.** `Enhancement` — **Pulumi CLI Support**

The agent now has Pulumi CLI bundled, enabling infrastructure-as-code workflows using Pulumi.
- Works alongside existing tools like `kubectl`, `aws`, and `gcloud`
- Allows agents to manage cloud infrastructure declaratively via Pulumi

Changes in: `Agent`

---

**6.** `Enhancement` — **Multi-Origin Ticket Support**

Tickets can now be created from and attributed to multiple sources — Slack, API, web UI — with origin tracked on each ticket.
- Enables better routing, filtering, and audit trails across channels
- Origin data available for reporting and analytics

Changes in: `Backend`

---

**7.** `Feature` — **AI-Assisted Markdown Editor**

A new standalone markdown editor with built-in AI editing support is now available within the platform.
- Useful for drafting and refining system prompts, project descriptions, and documentation
- AI can assist with editing and improving markdown content inline

Changes in: `Frontend`

---

**8.** `Enhancement` — **Project Task as Opening Chat Message**

When creating a ticket from a project, the task description is now automatically posted as the first message in the conversation.
- The agent immediately sees the full context without requiring the user to re-type it
- Reduces friction for project-driven ticket workflows

Changes in: `Frontend`

---

**9.** `Enhancement` — **Workspace Reports Enhanced**

Workspace reports now include project files and ticket names, giving a more complete view of all activity and output within a workspace.
- Project files included in report generation
- Ticket names surfaced for better report organization

Changes in: `Backend`

---

**10.** `Enhancement` — **Cost Optimization: Smarter Agent Planning**

The agent's planning and spec-writing prompts now only activate for ticket types that actually require them, reducing unnecessary token usage.
- Cuts cost on routine tasks without affecting quality on complex ones

Changes in: `Agent`

---

## March 24–31, 2026

---

**1.** `Feature` — **Stop Generation Mid-Response**

You can now stop the AI agent while it's actively generating a response or running a task.
- A stop button appears during streaming and immediately cancels the in-progress task
- Works across both chat streaming and background agent task execution
- No need to wait for a long task to complete before starting a new one

Changes in: `Agent` `Frontend`

---

**2.** `Feature` — **Scheduled Ticket Execution**

Tickets can now be scheduled to run automatically at a defined time — useful for recurring tasks, nightly checks, or timed automation without manual triggering.
- Schedule configured at ticket creation or update time
- Runs the ticket silently at the scheduled time

Changes in: `Backend`

---

**3.** `Feature` — **Microsoft SSO Login**

The AI helpdesk now supports Microsoft Single Sign-On for authentication, allowing users to log in with their existing Microsoft/Azure AD credentials.
- Integrates with existing Microsoft/Azure AD identity providers
- No separate password or account creation required

Changes in: `Backend`

---

**4.** `Enhancement` — **Multiple Personas per Workspace**

Workspaces now support multiple personas, giving more flexibility in how the AI behaves across different use cases within the same workspace.
- When creating a ticket, you can choose which persona to use for that conversation
- System prompt field removed from ticket creation — persona handles this instead

Changes in: `Frontend`

---

**5.** `Feature` — **Skills on Tickets**

Skills can now be assigned to tickets at creation time and managed throughout the ticket lifecycle.
- Gives precise control over which capabilities the agent can use in each conversation
- Skills are protected from accidental removal in the selection UI

Changes in: `Frontend`

---

**6.** `Feature` — **GRC (Governance, Risk & Compliance) Provider Tab**

A new GRC provider category tab is now available in the admin providers panel, joining the existing IT and GTM categories.
- Allows GRC tool integrations to be organized separately from IT/GTM providers

Changes in: `Frontend`

---

**7.** `Feature` — **Auto Ticket Title Generation**

Tickets now automatically generate a descriptive title based on the conversation content, so you no longer need to manually name every ticket.
- Title is generated by the agent after the first exchange
- Displayed in the ticket list and header immediately after generation

Changes in: `Agent` `Backend`

---

**8.** `Feature` — **AKS (Azure Kubernetes Service) Provider Support**

The agent now supports Azure Kubernetes Service as a provider type, expanding the range of cloud infrastructure it can work with.
- AKS clusters can be connected and managed via the agent
- Works alongside existing AWS and GCP provider support

Changes in: `Agent`

---

**9.** `Feature` — **GCP System Credential Support**

GCP system-level credentials are now supported, enabling deeper integration with Google Cloud infrastructure without per-user credential setup.
- System credentials apply across the workspace rather than per user
- Simplifies GCP-heavy deployments

Changes in: `Backend`

---

**10.** `Feature` — **Reports & Analytics API**

New reporting APIs are now available, laying the groundwork for analytics and reporting features within the AI helpdesk.
- Provides the data foundation for future reporting dashboards
- API-first design allows external tools to query report data

Changes in: `Backend`

---

**11.** `Enhancement` — **HTML Artifact Viewer Improvements**

HTML artifacts can now be viewed in fullscreen mode, and external links show a confirmation before navigating away.
- Dedicated expand button opens artifacts in a fullscreen overlay
- Prevents accidental navigation away from the current session

Changes in: `Frontend`

---

## March 17–24, 2026

---

**1.** `Feature` — **Real-Time Streaming Chat**

AI responses now stream to your screen as they are generated, rather than waiting for the full response to complete.
- Fixed intermittent cases where streaming would stall or produce malformed output
- Collaborative messages from other users in the same session now also appear in real-time

Changes in: `Backend` `Frontend`

---

**2.** `Feature` — **System Prompts for Workspaces, Projects & Personas**

You can now define custom system prompts on workspaces, projects, and personas to shape how the AI behaves in that context.
- System prompts render with full markdown formatting
- Viewable inline on the detail page; longer prompts open in a modal for easier reading
- Prompts defined at each level are automatically passed to the agent during conversations

Changes in: `Backend` `Frontend`

---

**3.** `Feature` — **Long-Lived API Tokens**

Users can now generate personal API tokens to authenticate with the AI helpdesk programmatically — useful for integrations and automation without interactive login.
- Tokens have configurable expiry dates; the last 4 characters are shown as a hint for easy identification
- Tokens can be revoked (active) or permanently deleted (expired/revoked) by the user
- Admins can view and manage all tokens across users from the Access Control panel

Changes in: `Backend` `Frontend`

---

**4.** `Enhancement` — **Ticket Name Prefixes**

Workspaces now support a short name field used as a prefix when generating ticket names, making tickets easier to identify across workspaces.
- Short names must be unique within a workspace and start with a letter
- Editable on both create and edit workspace forms

Changes in: `Backend` `Frontend`

---

**5.** `Feature` — **Ticket Summaries**

Tickets now automatically generate a compacted summary of the conversation, giving you a quick overview without scrolling through the full history.

Changes in: `Backend`

---

**6.** `Feature` — **Edit Ticket Scopes from Chat**

You can now reassign which integrations/tools (scopes) a ticket has access to directly from the chat interface — no need to recreate the ticket.
- At least one scope must remain selected
- Changes take effect immediately with success feedback

Changes in: `Backend` `Frontend`

---

**7.** `Enhancement` — **User Identity in Chat Messages**

Chat messages now show who sent them — display name (with fallback to email) and a color avatar.
- Makes it easier to follow conversations with multiple participants
- Mentions in activity chat now show user avatars and display names in the dropdown

Changes in: `Backend` `Frontend`

---

**8.** `Enhancement` — **Unread Message Badge**

The activity sidebar now displays an unread message count badge so you can see new messages arriving without keeping the chat panel open.
- Badge updates in real-time as new messages arrive
- Clears when the chat panel is opened

Changes in: `Frontend`

---

**9.** `Feature` — **Observability & Security Dashboards**

New dashboard views for Observability and Security metrics are now available in the admin panel.

Changes in: `Backend` `Frontend`

---

**10.** `Enhancement` — **Command Output in Chat**

Long command outputs in chat are now collapsed by default for a cleaner view, with a clear expand control to see the full output when needed.
- Expandable/collapsible with hover tooltips

Changes in: `Frontend`

---

## DuploCloud AI Suite Release — September 5, 2025

### Overview

We're excited to introduce **DuploCloud AI Suite**, a comprehensive artificial intelligence platform that transforms how you manage cloud infrastructure. This inaugural release brings intelligent automation to DevOps workflows through specialized AI Agents that work alongside your team to solve complex infrastructure challenges.

### What's New

#### AI Studio

**Build and Deploy Custom AI Agents**

AI Studio provides everything you need to create, customize, and deploy AI Agents tailored to your organization's needs:

* **Agent Specification Builder** - Define your Agent's capabilities and behavior
* **Vector Database Support** - Enable Agents to access and search your documentation and knowledge base
* **One-Click Deployment** - Automatically deploy Agents to Kubernetes
* **Agent Registration** - Seamlessly register deployed Agents into HelpDesk for immediate use

#### HelpDesk

**Intelligent Support with Human Oversight**

HelpDesk transforms traditional IT support through AI-powered assistance while maintaining complete human control:

**Smart Ticketing System**

* Create tickets and get matched with the most appropriate AI Agent
* View, search, and filter tickets
* Track Agent assignments and ticket status in real time

**Collaborative AI Assistance**

* **Human-in-the-Loop Approval** - All Agent actions require your explicit approval before execution
* **Shared Canvas** - Work side-by-side with AI Agents in a collaborative workspace
* **Interactive Terminal** - Share a live terminal where both you and the Agent can run commands
* **File Collaboration** - Agents can generate configuration files that you can edit and refine
* **Rich Content Support** - Full Markdown rendering with interactive Mermaid diagrams

**Advanced Security Controls**

* **Double Approval** - Sensitive commands require additional confirmation for extra security
* **Credential Proxying** - Agents use your permissions, never their own
* **Smart Prompt Suggestions** - Get started quickly with Agent-specific conversation starters

**Flexible Access**

* **Standalone Interface** - Full-featured HelpDesk application
* **Chat Bubble Integration** - Quick access from anywhere in the DuploCloud platform

### Available AI Agents

#### Kubernetes Agent

Your intelligent Kubernetes troubleshooting companion that can:

* Diagnose deployment issues and container problems
* Create new deployments and services
* Perform cluster maintenance and optimization tasks
* Provide expert guidance on Kubernetes best practices

#### Observability Agent

Powered by DuploCloud's Advanced Observability Suite, this Agent helps you:

* Retrieve and analyze metrics and logs for any microservice
* Identify performance bottlenecks and anomalies
* Get intelligent insights from your OpenTelemetry data
* **Coming soon:** Trace analysis and performance profiling

#### CI/CD Agent

Intelligent pipeline support that automatically:

* Monitors your Jenkins and GitHub Actions pipelines
* Creates support tickets when builds fail
* Attaches relevant logs, configuration, and error details
* Provides expert troubleshooting assistance for pipeline issues

#### Architecture Diagram Agent

Transform complex infrastructure into clear visuals:

* Generate architecture diagrams using natural language descriptions
* Automatically map relationships between services, databases, and infrastructure
* Create shareable Mermaid diagrams of your entire technology stack

#### Private GPT Agent

Secure AI assistance for security-conscious organizations:

* Private ChatGPT-like experience using AWS Bedrock
* Complete data privacy with enterprise-grade security
* Perfect for teams who need AI assistance without third-party data sharing

### Supporting Infrastructure

#### DuploCloud Cartography

* **Automatic Discovery** - Continuously maps your AWS, Kubernetes, and DuploCloud resources
* **Relationship Mapping** - Understands dependencies between microservices and infrastructure
* **Custom Dependencies** - Define application-specific relationships for complete visibility

#### DuploCloud Presidio

* **Data Protection** - Automatically redacts sensitive information in AI conversations
* **Customizable Rules** - Configures what data should be protected based on your security policies
* **Privacy-First** - Ensures sensitive data never leaves your environment

### Key Benefits

**Intelligent Automation** - AI Agents that understand your infrastructure and can take action with your approval

**Security First** - Human oversight for all actions with your credentials, never autonomous access

**Faster Resolution** - Collaborative workspace where you and AI work together to solve problems

**Better Insights** - Automatic diagram generation and intelligent analysis of your systems

**Enterprise Ready** - Private AI models with complete data privacy and security controls

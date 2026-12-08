---
description: What you can expect when a Forward Deployed Engineer onboards your team
---

# Onboarding

On Pro and Enterprise plans, a Forward Deployed Engineer onboards your team. This page describes how that onboarding runs. See [Plans and Support](duplocloud-support-options-standard-vs.-managed-operations.md) for what each plan includes.

{% hint style="info" %}
On the Starter plan you onboard yourself. Follow the [Quick Start](choose-your-path.md) to install the DevKit, connect your providers and run your first agent, then [deploy a portal to your cloud](deploy-to-your-cloud.md) when your team is ready to share it.
{% endhint %}

## Phase 1. Kickoff

During Kickoff, your team learns about the onboarding flow and what to expect in each phase. DuploCloud's team works closely with yours to review your project scope and objectives, technical details, and important dates and deadlines.

By the end of this phase, your DuploCloud portal is deployed in your own cloud account. We also ask for your feedback on the onboarding approach so we can keep improving it.

### Your Team Provides:

* Project details, including objectives, technical specifications, and dates or deadlines.
* A list of project members and roles.
* A cloud account for the portal, with the access the DuploCloud team needs to deploy it.
* Read-only access to the existing accounts, documents and repositories in scope.

### DuploCloud Provides:

* An introduction to the onboarding process.
* Your DuploCloud portal, deployed in your cloud account.

## Phase 2. Assessment and Project Planning

In Assessment and Project Planning, DuploCloud's engineers review your architecture, the infrastructure and tools in scope, and your compliance requirements. Together, we decide which [Marketplace agents](../marketplace-agents/README.md) cover your goals, whether any need configuring for your environment, and which custom agents to build. Our teams also agree on a working-session cadence that fits your timeline.

By the end of this phase, your team has access to the portal and a detailed project plan. No workloads have been deployed and no existing infrastructure has been connected yet.

### Your Team Provides:

* Confirmation of the services, environments and tools in scope.
* Questions or feedback on the project plan.
* Input for the working-session plan.

### DuploCloud Provides:

* A list of in-scope services and their status.
* A project plan for the initial deployment.
* A proposed structure of workspaces, providers and scopes.
* An assessment of which Marketplace agents to use and which custom agents to build.
* Portal access for your team.
* A recurring working-session schedule.

## Phase 3. Initial Deployment

In this phase, DuploCloud's engineers set up your development environment. We connect your cloud accounts, clusters, repositories and tools as providers, activate the agents in the plan, and build any custom agents. During the working sessions, we train your team on the platform as we go.

If you're connecting existing infrastructure, we map your existing development environments and namespaces, connect them to the agents for observability and security, and test the agentic workflows against them. We aim to cover most of the use cases in scope.

{% hint style="info" %}
In large organizations, onboarding aims to cover a representative set of use cases, and your internal teams extend it from there. In smaller organizations, onboarding can often cover nearly every use case and continue through to production.
{% endhint %}

### Your Team Provides:

* Any necessary application changes.
* Testing and sign-off of the development environment.

### DuploCloud Provides:

* A working development environment with the agreed agents, for testing.
* Training on the platform during the working sessions.
* Custom agents, where they're in scope.

## Phase 4. CI/CD and Release Management

In CI/CD and Release Management, we identify the services and pipelines in scope, agree on how agents fit into your release process, and set it up. For example, the [GitHub CI/CD Workflows](../marketplace-agents/github-ci-cd-workflows/README.md) agent can start, approve and follow your GitHub Actions runs. We also train your team to extend the setup to new services.

### Your Team Provides:

* Input on your pipelines and release process.
* Participation in knowledge sharing, training and demos.

### DuploCloud Provides:

* A working release process for the services in scope.
* Training so your team can extend it to new services.

## Phase 5. Production Deployment

Production Deployment focuses on your production environment. DuploCloud's team works with yours to confirm your high-availability requirements and apply any needed adjustments. We also review scale parameters, monitoring and alerting configuration, and data migration requirements, and agree on a production cutover plan.

In large organizations, this phase covers a subset of environments or use cases, and your internal teams continue from there.

### Shared Responsibilities

* Deploy the production environment.
* Test the production environment.
* Stabilize production applications.

## Phase 6. Onboarding Sign-off

Onboarding Sign-off makes sure your team is ready to run the platform day to day. We review your ongoing support needs, discuss your plans for the next 3 to 6 months, and agree on next steps with DuploCloud's support team so the handover is smooth. DuploCloud also delivers an updated architecture diagram. Finally, we ask for your feedback on the onboarding experience, which helps us improve the process.

### Your Team Provides:

* Feedback about the onboarding experience.

### DuploCloud Provides:

* An outline of your next steps with DuploCloud's support team.
* An updated architecture diagram.

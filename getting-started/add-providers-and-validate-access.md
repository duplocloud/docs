---
description: Connect a provider, give the agent a scope on it, and open a ticket that checks what the agent can reach.
---

# Add Providers and Validate Access

Agents work on your systems through **providers**. In this step you connect one, then open your first **ticket** and ask the agent to confirm what it can reach.

## Providers, scopes and tickets

* A **provider** is a connection to a system the agent works on: a cloud account, a Kubernetes cluster, a Git host, an observability or incident tool, and more. It holds the credentials the platform uses to reach that system. See [Providers](../armor/providers/README.md).
* A **scope** sets which part of a provider the agent may use, with which credential, for example one region or a set of resource types.
* A **ticket** is a task you give the agent. Each ticket is its own Claude session, and the agent can only use the scopes and command permissions you choose for that ticket. See [Tickets](../armor/tickets.md).

## What you need

* The DevKit running, and signed in as the admin user. See [Install the DevKit](install-the-devkit.md).
* A system you want the agent to work on, such as an AWS, Azure or GCP account, a Kubernetes cluster or a GitHub organization, and a credential for it. Read-only access is enough for this step.

## Connect a provider and check access

{% stepper %}
{% step %}
### Add the provider

Go to **Providers**, open the tab for your system's category, such as **Cloud**, **Kubernetes** or **Source Control**, and add the provider. Then add a credential to it, and create a scope that uses that credential.

The fields and credential types differ for each system. Follow its page in [Connecting Providers](integrating-providers/README.md), for example [AWS](integrating-providers/amazon-web-services-aws.md), [Azure](integrating-providers/microsoft-azure.md), [GCP](integrating-providers/google-cloud-platform-gcp.md) or [GitHub](integrating-providers/github.md).
{% endstep %}

{% step %}
### Give your workspace the scope

A ticket can only use the scopes its workspace has. Open your workspace under **Administration → Workspaces**, go to the tab for the provider's category, and add your new scope. See [Viewing a Workspace](../armor/workspaces.md#viewing-a-workspace).
{% endstep %}

{% step %}
### Open a ticket

Go to **HelpDesk → Add Ticket**. Select your new scope, then describe the task. To check access, ask something like:

* *Using the selected scope, show me what you can access. List a few resources you can read, and tell me about anything you tried and couldn't reach.*
* *Check your access to this provider with read-only commands, show me the output, and tell me which permissions I'd need to add for anything that failed.*

Submit the ticket. The agent asks before it runs a command that isn't pre-approved. Approve the read-only ones.
{% endstep %}

{% step %}
### Read the answer

The agent reports back in the ticket with what it could reach and anything it was denied. If something is missing, change the credential's permissions or the scope, then ask again in the same ticket.
{% endstep %}
{% endstepper %}

## What you just did

You connected a system as a provider, gave the agent a scope on it, and opened a ticket where the agent confirmed what it can reach. This is how the agent reaches your systems: through providers and scopes you control, in tickets you can follow.

**Next step in the Quick Start:** [Try a Marketplace Agent](try-a-marketplace-agent.md).

---
description: Activate agents from the Agent Marketplace, and build your own in Agent Studio.
---

# Agents

Agents add capabilities to the platform — API resources, menu entries, and skills — loaded at runtime without redeploying the portal. Whether you activate one from the Marketplace or build your own, the portal calls it an **agent**.

There are two places to work with agents, and they do different jobs:

|                       | Where                               | What it's for                                                   |
| --------------------- | ----------------------------------- | --------------------------------------------------------------- |
| **Agent Marketplace** | **Administration → Marketplace**          | Activate published agents and manage what's running on the platform |
| **Agent Studio**      | **Agent Studio** within a workspace | Build a new agent from a description                            |

Start with the Marketplace — activating something that already exists needs no source control and no build.

***

## Activating an agent

Go to **Administration → Marketplace**. The **Agents** page has two tabs: **Activated Agents** and **Agent Marketplace**.

### Activated Agents

Summary tiles across the top show how many agents are activated (with how many are active, disabled or failed), how many need attention, and when the set last changed. The table is grouped into a tab per agent; anything that doesn't belong to an agent appears under **Other**. Each table lists the name, **Agent Id**, version, status, resource count, the menus it adds, whether it is tracked in source control, and when it was last updated.

![Activated Agents](../.gitbook/assets/manage-agents-step-01-activated-agents.png)

Use the search box and the **All statuses / Active / Disabled / Failed** filters to narrow the list — **Failed** is the one to check when an agent's resources or menus aren't appearing.

### Agent Marketplace

The **Agent Marketplace** tab is the catalog of agents you can activate. Search by name, or use the chips under the search box to filter by category, by **Free**, or by **Active**. Each chip shows how many agents it matches. **Recommended for you** highlights a few agents at the top, and **All agents** lists the rest, with **Refresh** to re-read the catalog.

![Agent Marketplace](../.gitbook/assets/manage-agents-step-02-agent-marketplace.png)

Each card shows the agent's category, a one-line summary, and its state: **Free**, **Active** with the installed version, a trial end date, or a payment issue. Its button is **Activate**, **Buy**, or **Open** for an agent that's already active.

{% hint style="info" %}
If the catalog shows **No agents are published yet**, or a banner says the agent catalog is unreachable or no license is installed, the platform can't load the catalog. Check the platform's license and its connection to DuploCloud.
{% endhint %}

### Agent details

Click an agent to open its details. Across the top are its **Version** and release date, its **Category**, its **Access** (for example, included in your license), and where it sits in the **Left nav**. Below that:

* **About**: what the agent does, and its main capabilities
* **Version history**: pick any published version to read its release date, description and changelog. Choosing a version here only shows its notes. **Activate** always installs the version shown at the top.
* **Where it lives in your nav**: the place the agent takes in the left nav, with **Change** to move it. See [Choosing where an agent appears](#choosing-where-an-agent-appears).
* **Details**: the publisher, the installed version, the price and access, the **Manifest ID** and the **Agent ID**
* **Resources**: links to the agent's documentation, a demo, and its source repository, when the agent has them

![Agent details](../.gitbook/assets/manage-agents-step-03-agent-details.png)

![Version history](../.gitbook/assets/manage-agents-step-04-version-history.png)

Once an agent is active, its details offer **Open** to go to it and **Deactivate** to turn it off, plus **Update to** a newer version when one is available. See [Updating and rolling back](#updating-and-rolling-back).

### Choosing where an agent appears

The left nav is grouped by agent. Each agent you activate gets its own place, which you choose when you activate it and can change later from **Change** in its details.

The picker shows your current left nav with the agent highlighted in its recommended spot.

* Drag the agent up or down to change its place in a section, or into any section. A closed section opens as you drag over it.
* Drop it on a section's name to put it at the end of that section.
* **New section** gives the agent a section of its own.
* Without a mouse, use the agent's ↑ and ↓ buttons, or focus it and press ↑ or ↓. **Alt** + ↑ or ↓ jumps a section.
* After you move it, **Use the recommended spot** puts it back where DuploCloud suggests.

![Choose where the agent lives](../.gitbook/assets/manage-agents-step-05-nav-placement.png)

Click **Save**. Your choice is kept through upgrades. An agent that adds admin pages has a separate place in the **AI Admin** nav, which you choose the same way.

### Activating an agent from the Marketplace

Click **Activate** on the agent's card or in its details. The first time, the [DuploCloud Console](../getting-started/console.md) opens in a new tab, in the DevKit and on a portal in your cloud alike. Sign in with your **DuploCloud Console account** and accept the Marketplace terms. The Console then sends you back to the portal to choose where the agent appears in your nav, and the install starts. Later, the Console tab sends you straight back while you're still signed in to it.

{% hint style="info" %}
Your Console account is not your portal login. It's the DuploCloud account your license belongs to, with its own sign-in. When you got your DevKit license, DuploCloud created a Console account for that email address. To sign in to it the first time, enter the email and choose **Email me a sign-in code**. If you don't have a Console account yet, choose **Sign up**.
{% endhint %}

#### Agents that depend on other agents

Some agents need other agents to work. When you activate one of them, an **Activate** window lists the agents it depends on before anything installs. Each one shows whether it's already **Installed**, **Owned** by your company, or **Will install**.

* Untick an optional agent to skip it. You can activate it later.
* Required agents, and agents that a ticked agent needs, stay ticked.
* An agent your company doesn't own yet shows **Buy**. You need to buy it before you can continue.

The installer adds a few agents at a time, so the last ones in a long list can take a few more minutes.

#### Setting up an agent after you activate it

Some agents have a setup page, for example to add the connections they need. When an agent like this finishes installing, the portal asks **Set it up now?** Choose the setup button to go straight to its setup page, or **Not now** to do it later.

You can come back to it at any time. Setup pages are listed under **Agent Setup** in the **AI Admin** nav, and the agent's details in the Marketplace show the same setup button once it's active.

### Choosing which workspaces an agent is available in

Each agent is available in **all workspaces** (including ones created later), in a **fixed list** of workspaces, or in **none**. Only administrators can change this. An agent that isn't available in a workspace doesn't show in that workspace's menu, and its pages, tickets and skills can't be used there. A request to it from that workspace is refused with the error `agent_not_enabled_in_workspace`.

When you activate an agent, the **Activate** window has an **Available in** choice:

* **All workspaces, including new ones**: the agent's pages show in every workspace, including ones created later. This is the default.
* **Only these workspaces**: tick the workspaces that get it, or use **Select all**. Workspaces created later don't get the agent; you add them by hand. If you tick none, the agent shows in no workspace until you add it to one.

<!-- screenshot-needed: the Activate window showing the "Available in" choice with "Only these workspaces" selected and the workspace checkboxes -->

In the Activate window, the current workspace is ticked by default, and a warning shows if you tick none.

To change it later, open an activated agent's details. The **Available in workspaces** card summarizes the choice: all workspaces, a count of workspaces, or a **Not added to any workspace** warning. **Show workspaces** lists the workspace names, and **Change** (it reads **Choose workspaces** if none is chosen yet) opens an **Available in workspaces** window with the same choices. Each workspace's description shows under its name. Moving an agent from all workspaces to a fixed list asks you to confirm, because workspaces created later won't get it. Removing an agent from a workspace also asks you to confirm.

<!-- screenshot-needed: an activated agent's details page showing the "Available in workspaces" card -->

You can also change it from these places:

* **Activated Agents** table: a **Workspaces** column shows where each agent is available. The row menu has a **Workspaces** item that opens the same **Change** window. This works for agents that aren't from the Marketplace too, such as registered or Agent Studio agents.
* An agent's own page: for agents that aren't from the Marketplace, the page has an **Available in workspaces** section with a summary, the workspace names and **Change**. The header menu has **Change workspaces**. An agent that only adds **AI Admin** pages shows a short note instead.
* A workspace's page: open the workspace and use its **Agents** tab to add or remove agents. **Add** is disabled, with the reason shown, when there is nothing to add. The form for adding a workspace also has a checklist of agents, each with a one-line description. System workspaces don't show the **Agents** tab or the checklist.

<!-- screenshot-needed: a workspace's Agents tab listing agents with the Add button -->

In Agent Studio, if **Open** is blocked because the agent isn't in the current workspace, a note says so. AI Admin users also get a **Manage workspaces** link to the agent's page.

After you disable, enable or delete an agent, or change its workspaces, the left menu updates right away. If you open a link to an agent that isn't available in the current workspace, you land on the workspace home with a warning.

Agents that other agents depend on are handled for you:

* Adding an agent to a workspace also adds the agents it requires. The confirmation message names any that were added.
* You can't remove an agent from a workspace while another agent there needs it. If the agent is only an optional dependency, you're asked to confirm first.

Agents that only add pages to the **AI Admin** nav show **AI Admin agent: not assigned per workspace.** They aren't assigned to workspaces.

{% hint style="info" %}
Existing agents stay available in all workspaces, so nothing changes until you narrow one. Agents built in Agent Studio for the first time are available only in the workspace they were built in. Updating, rolling back, disabling or enabling an agent keeps its workspace choice. Deleting an agent removes it.
{% endhint %}

### Updating and rolling back

When a newer version of an active agent is published, its details show **Update to** that version.

If an update causes problems, its details offer **Roll back to** the previous version. After you confirm, the agent restarts on the older build. Data the newer version wrote stays as it is.

A rolled-back agent shows a **Pinned** badge with its version, and updates are held at that version until you install a newer one. To resume updates, activate the latest version from its details.

### Inspecting an activated agent

Opening an agent from the **Activated Agents** table shows what it actually contributes to the platform.

![Agent detail](../.gitbook/assets/manage-agents-step-06-agent-detail.png)

The header carries its status, **Agent Id**, version, and last-updated time. Below that:

* **Load Context** — the fully-qualified identifier and version the platform loaded
* **Source Control** — the repository it is tracked in, or **Not tracked** for a zip upload
* **Menu Entries** — how many navigation entries it adds
* **Skills** — the skills it registers, with their fully-qualified paths
* **Resources** — the API resources it registers, by origin type, sub-type, and REST segment

Three tabs give more detail: **Overview** (above), **Menu** (the navigation entries it adds), and **Manifest** (the raw declaration).

The **Actions** menu on the detail page lets you **Disable** an agent without removing it — its resources and menus stop loading, and the status changes to Disabled — or **Enable** one that is currently disabled. **Delete** unloads the agent and removes its record. Each asks for confirmation first. The same actions are on each row's menu in the table, where delete is labelled **Delete Agent**.

### Registering an agent from a file

If you have a built agent that isn't in the catalog, click **Register**. The **Register agent** dialog asks for its `agent.zip`. A package from an older build named `extension.zip` works too.

![Register agent](../.gitbook/assets/manage-agents-step-07-register-modal.png)

The agent is hot-loaded without a restart. Agents registered this way show **Not tracked** under Source Control, since there's no repository behind them.

The dialog also asks where a new agent goes: **All workspaces, including new ones** (the default) or **Only these workspaces**. If saving the workspace choice fails, a warning tells you the agent is in all workspaces; use **Change** on the agent to fix it. A newer version of an agent that is already installed keeps its workspaces. **Register** stays disabled until the agent list has loaded.

![Register agent dialog with the Available in choice All workspaces, including new ones, or Only…](../.gitbook/assets/armor-manage-agents-register-agent-dialog-with-the-available.png)

See [Choosing which workspaces an agent is available in](#choosing-which-workspaces-an-agent-is-available-in).

***

## Building an agent in Agent Studio

Agent Studio is the authoring side, scoped to a workspace rather than the platform. Go to **Agent Studio** in the workspace navigation. It lists the agents being built in the workspace, with tiles for the total, how many are ready, in progress, or need attention.

![Agent Studio](../.gitbook/assets/extensions-step-06-agent-studio.png)

Click **New Agent**. The form has two steps.

**Details:**

* **Agent name** — becomes the resource type, generated like a built-in resource
* **Icon** — the menu icon for the generated resource
* **Scopes** _(optional)_ — credentials the agent uses to test the new resource's APIs while building
* **Use source control** — off by default. Off, the agent builds a throwaway copy and hot-loads it. On, the agent is authored inside your Git repository, and you also provide:
  * **Repository scope** — a GitHub scope; the agent clones, commits, and pushes with its credentials
  * **Git organization**, **Repository** (type a name to use one that doesn't exist yet), and **Branch**

![New Agent](../.gitbook/assets/extensions-step-07-new-extension.png)

**Requirements:** describe what the agent should do, in Markdown, and optionally attach requirement files. Click **Next** to move from Details to Requirements, and **Back** to revise.

Clicking **Create & Build** starts a build that writes your agent against your requirements and loads it into the platform. You can refine the details in the provisioning ticket, where an **Agent Preview** shows the result once it's loaded.

Once built, an agent's detail page in Agent Studio shows its **Agent ID** and has:

* **Spec / Result** — switch between what you asked for and what was built
* **Ask the Agent** — reopen the provisioning ticket to keep working on it
* **Source control** tab — review changes, then **Commit…**, **Push changes**, or **Resync** with the remote (when source control is on)
* **Deprovision** — tears the agent back down, removing what it contributed

{% hint style="info" %}
Source control is optional. Turn it on when you want the agent's code kept in your own GitHub repository; leave it off to build and hot-load a copy without one. If you only want to use an agent someone else has published, activate it from the **Agent Marketplace** instead.
{% endhint %}

***

## Which one should I use?

* **Activate from the Agent Marketplace** when the capability already exists. No build, no repository, no scope.
* **Register a zip** when you have a built agent that isn't published to the catalog.
* **Build in Agent Studio** when you need something that doesn't exist yet — with source control on if you want to maintain it in your own repository.

To build your first agent step by step, see [Build Your Own Agent](../getting-started/build-your-own-agent/README.md).

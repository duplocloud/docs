---
description: Choose which external hosts agents can reach when they run commands, for the whole platform or one workspace.
---

# Network Egress

Network Egress controls which external hosts an agent can connect to when it runs a command or fetches a URL. When enforcement is on, an agent can reach only the domains on the allowed list, plus a few hosts it always needs. Anything on the denied list is blocked.

Go to **Administration → LLM Settings → Agent Policies**, then open the **Network Egress** tab.

![Network Egress tab at Global scope](../../.gitbook/assets/network-egress-step-01-global.png)

***

## Scope

Pick a **Scope** at the top of the page:

* **Global** — applies to every workspace. This is also the only scope where enforcement can be turned on or off.
* **Workspace** — pick a **Workspace** to add domains for that workspace only. A workspace's allowed and denied domains are added to the Global ones; they don't replace them.

At Workspace scope the page shows whether enforcement is currently on or off, and the Global allowed domains appear as locked rows.

![Network Egress at Workspace scope](../../.gitbook/assets/network-egress-step-03-workspace.png)

***

## Turn enforcement on or off

The **Enforce network egress** switch is shown at Global scope:

* **On** — agents can reach only the allowed domains, plus the locked ones.
* **Off** — agents can reach any host, and neither list applies. The page shows a warning while enforcement is off.

Flip the switch and click **Save**. You're asked to confirm, and the change applies to every workspace from the next message; no restart is needed.

{% hint style="warning" %}
Before turning enforcement on, check that the allowed list covers every API and tool your agents call, such as a self-hosted Grafana. Commands that call any other host fail mid-run.
{% endhint %}

Enforcement is off on a new install. Its first value comes from the Helm value `bootstrap.networkEgress.enabled` (default `false`). After that, only this switch changes it, so a later Helm upgrade doesn't turn it back on or off.

***

## Allowed Domains

Type a domain and press **Enter**, a comma or a space to add it. Click **×** on a domain to remove it.

* A domain covers its subdomains: `example.com` also allows `api.example.com`.
* An IP address matches exactly.
* CIDR ranges aren't supported.
* A full URL or `host:port` is reduced to its hostname.

### Locked domains

Some domains are always allowed and can't be removed here. Each shows where it comes from:

* **Required** — hosts the agent needs to report back to the platform.
* **Deployment** — domains set in the Helm values (`duploAgent.networkEgress.allowedDomains`).
* **Global** — at Workspace scope, the domains allowed at Global scope.

Each ticket's own cluster API endpoints, MCP servers, and the cloud and source-control providers it holds credentials for are also allowed automatically, so you don't need to add them.

### Add popular domains

Cloud providers and other common services aren't allowed by default. To add the ones your agents use, click **Add Popular Domains**. Tick a whole group or pick single domains, then click **Add Selected**. Domains you already allow are marked.

![Add Popular Domains picker](../../.gitbook/assets/network-egress-step-02-popular.png)

The groups are DuploCloud, Cloud providers, Source forges, Package indexes and Infrastructure as code.

### Add a provider's domains when you set up a scope

When you add a provider or a scope, the **Set up scope** window opens. Below **Workspaces & Prompt Snippets** it has an optional **Network Egress** section, so you can allow a provider's domains without a separate trip to this page.

* The section suggests domains found in the provider's settings, such as its account ID, metadata, non-secret credential URLs and cloud type. Fields marked sensitive are never used. Each suggestion is a chip; click **×** to remove any agents don't need, or type more domains and press **Enter**, a comma or a space.
* Under **Add to**, choose **Global allow-list**, or **Workspace allow-lists** and select one or more **Workspaces**.
* Click **Save**. Domains are added to the existing list; nothing already allowed is removed. The window shows progress for each list it updates.
* **Save** is disabled while a domain is invalid, or when you choose **Workspace allow-lists** without selecting a workspace. A domain that overlaps a denied entry shows a warning: denials win, so agents still can't reach it.
* If network egress isn't enforced, or agents can already reach the provider, the section shows a short note instead. Click **Add domains anyway** or **Add a domain** to open the editor.

![Set up scope window with the Network Egress section showing a suggested domain chip and the Add to d](../../.gitbook/assets/armor-access-control-network-egress-set-up-scope-window-with-the-network-egr.png)

***

## Denied Domains

Domains on the denied list are always blocked, even when they're also on an allowed list. Denied domains set at Global and Workspace scope both apply.

A denial can't override a locked allowed domain. If a denied domain overlaps one, the page warns you and the agent ignores the denial.

***

## Save or discard

Click **Save** to store the changes for the selected scope, or **Discard Changes** to go back to what's stored. Saved changes apply from the agent's next message.

***

## Allow all hosts

To let agents reach every host except the denied list, while keeping enforcement on, add the allow-all setting. There's no switch for it on this page. Add it from [System Settings](../settings.md#system-settings) as a **Custom Setting**:

| Field     | Value                    |
| --------- | ------------------------ |
| **Type**  | Flag                     |
| **Name**  | `networkEgress.allowAll` |
| **Value** | `true`                   |
| **Label** | `network-egress`         |

Allow-all works only at Global scope; a workspace-level value is refused. With allow-all on:

* The denied list still applies.
* Malformed or ambiguous hostnames are still refused.
* The allowed list is kept, so setting the value back to `false` restores it.

Allow-all only matters while enforcement is on. When enforcement is off, agents can already reach any host.

---
description: Register an MCP server and give it a provider, credential and scope so agents can call its tools from tickets.
---

# MCP Server

MCP (Model Context Protocol) servers extend the AI agent with external tool capabilities. Once an MCP server is registered in DuploCloud AI Suite, agents can call its tools from any ticket that includes the server's scope.

Setting one up takes two stages:

1. **Register the MCP server** under **Administration → Settings → MCP Servers** — its endpoint and transport, or a raw JSON config.
2. **Create a Provider, credential, and Scope** that bind the server to a set of credentials. The Scope is what you attach to a ticket.

---

## Stage 1 — Register the MCP server

Navigate to **Administration → Settings → MCP Servers**. The page lists every registered server as a card showing its transport and endpoint, with search, a provider-type filter, and sorting.

![MCP Servers list](../../.gitbook/assets/mcp-server-v2-step-01-mcp-servers-list.png)

Click **+ Add MCP Server**. The form opens in two sections — **Basic** and **Metadata** — tracked in the rail on the right.

![Add MCP Server, empty](../../.gitbook/assets/mcp-server-v2-step-02-add-server-empty.png)

Fill in the **Basic** section:

* **Name** — a display name for the server
* **Description** _(optional)_
* **Provider Type** _(optional)_ — links the server to a provider category for organizational purposes
* **Config Type** — **HTTP/SSE** for a standard remote endpoint, or **Raw** to supply a full JSON config
* **API Endpoint** — the MCP server's HTTP endpoint URL
* **Transport** — the transport value, typically `http` for standard HTTP or `sse` for Server-Sent Events

![Add MCP Server, filled in](../../.gitbook/assets/mcp-server-v2-step-03-add-server-filled.png)

Click **Next** for the optional **Metadata** section, where you can attach arbitrary key/value pairs to the server.

![Metadata section](../../.gitbook/assets/mcp-server-v2-step-04-add-server-metadata.png)

Click **Create**. The new server appears in the list and is available to be linked to a Scope.

![Server created](../../.gitbook/assets/mcp-server-v2-step-05-server-created.png)

### Using a raw JSON config instead

Selecting **Config Type → Raw** replaces the endpoint and transport fields with a **Raw Config** editor, for servers that need a full configuration block rather than a single URL — for example a command-launched server.

![Config Type set to Raw](../../.gitbook/assets/mcp-server-v2-step-06-add-server-raw-config.png)

Raw configs support **credential placeholders**, so secrets and per-environment values are resolved at runtime rather than stored inline. Use `${credential.<key>}` for any value that should come from the Scope's bound credentials:

```json
{
  "mcpServers": {
    "grafana": {
      "command": "uvx",
      "args": ["mcp-grafana"],
      "env": {
        "GRAFANA_URL": "${credential.url}",
        "GRAFANA_SERVICE_ACCOUNT_TOKEN": "${credential.token}"
      }
    }
  }
}
```

See [Credential Placeholders](credential-masking-for-mcp-servers.md) for the full reference.

{% hint style="info" %}
Placeholder keys are case-sensitive and must match the credential field names exactly — `${credential.token}` resolves a credential field named `token`, not `Token` or `TOKEN`.
{% endhint %}


### Require each user to sign in (OAuth)

For an MCP server that uses OAuth, such as GitHub or Linear, turn on **Require each user to sign in (OAuth)** in the **Basic** section. Each user then authorizes the server once with their own account, and their own permissions on that service apply. Leave it off to use one shared credential for everyone.

![Require each user to sign in turned on](../../.gitbook/assets/mcp-oauth-step-01-toggle.png)

With it on, more fields appear:

* **Fetch from server** — asks the server's **API Endpoint** what it advertises: the scopes it offers and whether it supports dynamic client registration. Nothing is saved. For a **Raw** config, the config must hold a single server entry with a `url`.
* **Scopes** — the scopes to request when a user authorizes. Pick from the list that **Fetch from server** returns, or type your own. If you leave it empty, every scope the provider advertises is requested, so select only the ones the integration needs. The provider may grant fewer.
* **Dynamic Client Registration** — on by default. DuploCloud registers itself with the provider automatically, so you don't need a Client ID or Client Secret.
* **Client ID** and **Client Secret** — for a provider that doesn't support dynamic registration, turn **Dynamic Client Registration** off and enter the details of an OAuth app you registered with the provider. Leave **Client Secret** empty for a public client. The secret is stored encrypted and never shown again; leaving the field empty when editing keeps the stored one.

When **Fetch from server** finds that the provider supports dynamic registration, it tells you to leave it on:

![A provider that supports dynamic registration](../../.gitbook/assets/mcp-oauth-step-04-linear-probe.png)

When the provider doesn't support it, the page asks for a Client ID instead, and warns you if no scopes are selected:

![A provider that needs a Client ID](../../.gitbook/assets/mcp-oauth-step-03-github-client.png)

When you register an OAuth app with the provider by hand, set its redirect (callback) URL to:

```
https://<your-helpdesk-host>/v1/aiservicedesk/mcp/oauth/callback
```

{% hint style="info" %}
OAuth works only for servers reached over a URL. A server launched by a command in a raw config can't use it.
{% endhint %}

An OAuth server still needs a Scope (Stage 2) so it can be attached to tickets. The user's own token is sent as the `Authorization` header and replaces any `Authorization` value in the Resource Map, so you can **Skip** the Credentials section. See [Connecting an OAuth server from a ticket](#connecting-an-oauth-server-from-a-ticket) for what users see.

---

## Stage 2 — Create the Provider, credential, and Scope

A **Provider** holds the credentials, and a **Scope** binds those credentials to the MCP server. Both are created in a single flow.

Navigate to **Administration → Settings → Providers**, select the tab matching your server's category (for example **Other** for a generic tool, or **Observability** for Grafana), and click **+ Add Provider**.

The page walks through three sections in order — **Provider Details**, **Credentials**, and **Scope** — shown in the rail on the right.

![Add Provider, Provider Details empty](../../.gitbook/assets/mcp-server-v2-step-07-provider-step1-empty.png)

### Provider Details

* **Name** — a name for this provider
* **Description** _(optional)_
* **Type** — the provider category
* **Account ID** — an identifier for the provider account; any string works if it isn't needed for routing
* **Metadata** _(optional)_ — key/value pairs

![Provider Details filled in](../../.gitbook/assets/mcp-server-v2-step-08-provider-step1-filled.png)

Click **Next**.

### Credentials

Give the credential set a **Name**. The fields below it depend on the provider **Type** you chose — an AWS provider asks for a credential type and access keys, a Kubernetes provider asks for a token or role, and a generic provider takes key/value pairs.

![Credentials section](../../.gitbook/assets/mcp-server-v2-step-09-provider-step2-credentials.png)

For a raw-config MCP server, add one credential field per `${credential.*}` placeholder used in the config, matching the placeholder keys exactly.

![Credentials filled in](../../.gitbook/assets/mcp-server-v2-step-10-provider-step2-filled.png)

Click **Next**. You can also **Skip** this section and add credentials later from the provider's detail page.

### Scope

The Scope is what ties everything together and what you select when creating a ticket.

* **Name** — the scope name shown in the ticket form
* **Description** _(optional)_
* **MCP Server** — select the server registered in Stage 1
* **Resource Map** _(optional)_ — **Key** plus one or more **Values**

![Scope section](../../.gitbook/assets/mcp-server-v2-step-11-provider-step3-scope.png)

The credential created in the previous section is carried forward automatically and shown read-only.

{% hint style="info" %}
**How the server authenticates depends on its Config Type.**

* **HTTP/SSE** — the agent authenticates with the Resource Map. An `Authorization` key is sent as the request's `Authorization` header, with `Bearer ` added if the value doesn't already start with it. Other keys are added to the server's connection settings as-is, except `type`, which is ignored because the server's **Transport** decides it. The scope's credential is not used, so you can **Skip** the Credentials section. Resource Map values are not stored as secrets.
* **Raw** — the credential is used, through the `${credential.<key>}` placeholders in the raw config.

The MCP server's **Provider Type** must match the provider's **Type** exactly, or the scope fails to save. For a provider on the **Other** tab, register the server with provider type `other`.
{% endhint %}

![Scope filled in](../../.gitbook/assets/mcp-server-v2-step-12-provider-step3-filled.png)

Click **Create**. A confirmation appears, followed by an **Attach Scope to Workspaces** prompt — select the workspaces that should have access to this scope, or **Skip** to attach them later.

![Provider created, attach scope to workspaces](../../.gitbook/assets/mcp-server-v2-step-13-provider-created.png)

---

## Using the MCP server from a ticket

With the Scope configured, create a ticket and select that scope. The agent then has access to the server's tools for the life of that ticket, authenticated as described under [Scope](#scope) — tools are named `mcp__<server>__<tool>`.

Before each request it handles, the agent rebuilds its MCP configuration from the ticket's scopes. For a raw-config server, every `${credential.*}` placeholder is resolved from the bound credentials at that point; a server whose config references a credential key that doesn't exist is left out. The stored MCP server record keeps only the placeholders, never the resolved secrets.

### Connecting an OAuth server from a ticket

When the agent needs an OAuth server that you haven't authorized yet, the turn pauses and a prompt appears above the message box: **Connect an integration to continue**. It lists each server that needs authorizing, with a **Connect** button.

![The Connect prompt above the message box, for a server named linear](../../.gitbook/assets/mcp-oauth-step-05-connect-prompt.png)

Click **Connect**. A pop-up window opens on the provider's sign-in and consent page. After you approve, the pop-up closes, the server shows **Connected**, and the agent carries on with the turn. If the pop-up is blocked, allow pop-ups for the site and click **Connect** again.

You authorize each server once per Scope; later tickets that use the same Scope reuse the authorization. Access tokens are refreshed automatically, including mid-turn, so an expired token doesn't stop the agent. If the provider revokes access, the **Connect** prompt appears again the next time the agent needs the server.

### Controlling which tools the agent may call

By default the agent asks before running any MCP tool. The exception is [platform extension tools](#platform-extension-tools), some of which run without asking. Each ticket's **Details** panel has an **MCP Tool Permissions** entry for changing that.

![MCP Tool Permissions in the ticket Details panel](../../.gitbook/assets/mcp-tool-permissions-step-06-details-mcp-entry.png)

It opens the **MCP Tool Approval Settings** dialog:

![MCP Tool Approval Settings](../../.gitbook/assets/mcp-tool-permissions-step-07-mcp-modal-default.png)

* **Approve All** / **Reject All** — blanket rules for every tool on every server
* **Auto-approve these MCP servers** — every tool on a selected server runs without asking
* **Auto-reject these MCP servers** — every tool on a selected server is refused without asking

The server pickers list only the servers reachable from that ticket's scopes.

![Selecting a server to auto-approve](../../.gitbook/assets/mcp-tool-permissions-step-08-approve-picker-open.png)

For anything narrower than a whole server, expand **Advanced — edit raw patterns**. Patterns are regular expressions matched end to end against the full tool name, which always looks like `mcp__<server>__<tool>`; the `mcp__` prefix is required.

![Advanced raw patterns](../../.gitbook/assets/mcp-tool-permissions-step-09-advanced-raw-patterns.png)

{% hint style="warning" %}
Rejection wins over approval — if a tool is covered by both an approval and a rejection rule, it is rejected.
{% endhint %}

These settings apply to the one ticket, overriding the workspace defaults for that conversation only.

### Platform extension tools

Where extension tools are enabled for your installation, the agent can use the tools of DuploCloud platform extensions that a message names. You don't add these as MCP servers yourself. The agent connects to them with your own DuploCloud access.

Whether an extension tool asks for approval depends on the tool:

| Tool                                                      | Asks first? |
| --------------------------------------------------------- | ----------- |
| The extension marks it as requiring approval              | Yes         |
| The extension marks it as not requiring approval          | No          |
| Not marked, and read-only                                 | No          |
| Not marked, and listed in a skill's `allowed-tools`       | No          |
| Any other unmarked tool, including ones that make changes | Yes         |

A skill's `allowed-tools` list can't pre-approve a tool that requires approval. If the agent can't get the list of extension tools, none of them are pre-approved.

Tools that an administrator has blocked are refused.

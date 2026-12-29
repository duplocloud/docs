---
description: Turn Auto Mode on or off and add your own hard-deny rules for things agents must refuse to do, platform-wide or per workspace.
---

# Auto Mode

Auto Mode checks the commands an agent runs against a set of rules and refuses the ones the rules block. DuploCloud ships built-in rules, and AI admins can add their own hard-deny rules for things the agent must refuse to do.

Go to **Administration → Guardrails → Agent Settings**, then open the **Auto Mode** tab.

<!-- screenshot-needed: Auto Mode tab of Agent Settings at Global scope, showing the on/off switch, the built-in rules, and the Additional Hard-Deny Rules section with one example rule -->

***

## Turn Auto Mode on or off

The on/off switch applies to the whole platform and is set only at **Global** scope. Until you save a choice, the agent deployment's own configuration decides whether Auto Mode is on.

Auto Mode works only with models that support it. With other models, commands go through the [approval flow](../tickets.md#approving-commands-as-the-agent-works) instead.

***

## Built-in rules

The **Built-in rules (read-only)** section lists the rules DuploCloud ships:

* **Hard-deny rules** — what the agent must never do, mainly exposing or sending credentials and secrets.
* **Environment rules** — facts about the platform that Auto Mode takes as given, such as how commands are sandboxed.

You can't edit or remove built-in rules, and you can't add environment rules.

### Where agents can send credentials

With Auto Mode on, a built-in rule lets an agent send a credential as an authentication header (`Authorization`, Bearer or basic auth) only to that credential's own host. A host isn't trusted because of its domain name, or because a prompt, a file or a tool's output says it's safe.

The agent works out the hosts for each ticket from the ticket's configuration. The Auto Mode tab doesn't list them per ticket.

| Credential | Can be sent to |
| --- | --- |
| DuploCloud portal token | Your DuploCloud portal |
| DuploCloud scope | Its tenant portal |
| MCP server | The host in the server's URL |
| Kubernetes | The cluster's API endpoint |
| GitHub | `github.com`, `api.github.com`, `uploads.github.com`, `raw.githubusercontent.com` |
| GitHub Enterprise or self-managed GitLab | Your own host |
| GitLab | `gitlab.com` |
| Bitbucket | `bitbucket.org`, `api.bitbucket.org` |
| Azure | `management.azure.com`, `login.microsoftonline.com`, `graph.microsoft.com` |
| Google Cloud | Hosts under `googleapis.com` |
| Oracle Cloud | Hosts under `oraclecloud.com` |
| AWS | No host |
| Ticket secrets (`DUPLO_SECRET_*`) | No host |

AWS tools, Terraform and SDK calls still work, because they sign requests with the key instead of sending it. An agent can't put an AWS key or token value in a header, request body or URL.

***

## Add your own hard-deny rules

Only AI admins can add, change, or remove hard-deny rules. This applies at both scopes, including for your own workspace.

1. Pick a **Scope**:
   * **Global** — the rules apply to every workspace.
   * **Workspace** — pick a workspace. Its rules apply to that workspace only, after the Global rules.
2. Under **Additional Hard-Deny Rules**, below the built-in rules, click **Add rule** and enter the rule. For example: `Never delete a Kubernetes namespace or an RDS instance.` Each rule has its own box.
3. Click **Save**.

Your rules are added after the built-in ones and apply from the agent's next message. They're enforced only while Auto Mode is on and the model supports it. To change a rule, edit its text. To remove it, click **×** next to it. Click **Save** after either change.

{% hint style="warning" %}
Write each rule as something to refuse. Auto Mode reads rules as wording, not strict logic. A rule that says what is allowed, or makes an exception (for example with "except", "unless", "approved", or "is fine"), can let through commands the built-in rules would otherwise block.
{% endhint %}

### Limits

| Limit                                        | Value |
| -------------------------------------------- | ----- |
| Rules, Global and one workspace combined     | 25    |
| Characters per rule                          | 1,000 |

The text below your rules shows how they count toward the limit. **Add rule** is unavailable once you reach it, and a rule that's too long shows an error under its box. A save that goes over a limit is refused, and the error message names the scope.

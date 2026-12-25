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

***

## Add your own hard-deny rules

Only AI admins can add, change, or remove hard-deny rules. This applies at both scopes, including for your own workspace.

1. Pick a **Scope**:
   * **Global** — the rules apply to every workspace.
   * **Workspace** — pick a workspace. Its rules apply to that workspace only, after the Global rules.
2. Under **Additional Hard-Deny Rules**, click **Add rule** and enter the rule. For example: `Never delete a Kubernetes namespace or an RDS instance.`
3. Click **Save**.

Your rules are added after the built-in ones and apply from the agent's next message. To remove a rule, click **×** next to it, then click **Save**.

{% hint style="warning" %}
Write each rule as something to refuse. Auto Mode reads rules as wording, not strict logic. A rule that says what is allowed, or makes an exception (for example with "except", "unless", "approved", or "is fine"), can let through commands the built-in rules would otherwise block.
{% endhint %}

### Limits

| Limit                                        | Value |
| -------------------------------------------- | ----- |
| Rules, Global and one workspace combined     | 25    |
| Characters per rule                          | 1,000 |

A save that goes over a limit is refused, and the error message says which scope's rules to fix.

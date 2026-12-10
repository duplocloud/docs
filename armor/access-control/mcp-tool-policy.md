---
description: Set which MCP tools agents may use without asking and which they may never use, for the whole platform, a workspace or a project.
---

# MCP Tool Policy

MCP Tool Policies let administrators define, once, which MCP tools an agent may call without asking and which it may never call — applied platform-wide, per workspace, or per project, rather than set up by hand on every ticket. An **MCP Tool Policy** holds the regex rules, and an **MCP Tool Policy Mapping** applies a policy to a scope. It works like [Command Policy](command-policy.md), but for MCP tool names.

Go to **Administration → Guardrails → MCP Tool Policy**. The page has two tabs: **Definitions** (the policies) and **Mappings**.

![MCP Tool Policy page with the Policies and Mappings tabs and the policy list](../../.gitbook/assets/armor-access-control-mcp-tool-policy-mcp-tool-policy-page-with-the-policies-a.png)

***

## MCP Tool Policies

A policy holds two lists of regular expressions, one per line, matched against MCP tool names:

* **Allow List** — tools matching any pattern here are auto-approved
* **Block List** — tools matching any pattern here are always rejected

The cards at the top of the list show how many policies there are, the total allow and block patterns, and the most recently modified policy. A policy that is not yet mapped anywhere is marked **Not mapped**, because it is not enforced until it is mapped to System, a Workspace or a Project.

### Add an MCP Tool Policy

Click **+ Add** and fill in:

* **Name\*** — a label for the policy. It must start with a letter, and can't be changed after the policy is created.
* **Description** — optional
* **Allow List** — one regex per line, for example `mcp__github__get_.*`
* **Block List** — one regex per line, for example `mcp__github__delete_.*`

Click **Create**.

![Add MCP Tool Policy form filled in](../../.gitbook/assets/armor-access-control-mcp-tool-policy-add-mcp-tool-policy-form-filled-in.png)

A pattern must match the whole tool name, not just part of it. For example, `mcp__github__delete` does not match `mcp__github__delete_repo`; use `mcp__github__delete.*` to match both. Patterns are checked when you save, and a pattern that isn't a valid regular expression is rejected.

{% hint style="info" %}
A rule matches a tool by either of its names. A tool from a server named `k8s.prod` can be matched as `mcp__k8s.prod__x` or as `mcp__k8s_prod__x`, so a pattern written in either form is enforced.
{% endhint %}

***

## MCP Tool Policy Mappings

Open the **Mappings** tab. A mapping binds a policy to a level and, for Workspace and Project levels, to one or more targets.

Click **+ Add** and fill in:

* **Name\*** — a label for the mapping
* **Description** — optional
* **MCP Tool Policy\*** — the policy to apply
* **Level\*** — **System**, **Workspace**, or **Project**
* **Target Workspace(s)\*** / **Target Project(s)\*** — shown only for Workspace or Project level; select one or more

Click **Create**.

![Add MCP Tool Policy Mapping form at Workspace level](../../.gitbook/assets/armor-access-control-mcp-tool-policy-add-mcp-tool-policy-mapping-form-at-work.png)

***

## How MCP tool calls are evaluated

When the agent asks to use an MCP tool on a ticket, the rules are checked in this order, and the first one that matches decides:

1. The ticket's own rejected patterns reject the tool.
2. An admin **Block List** pattern rejects the tool.
3. The ticket's own approved patterns approve it.
4. An admin **Allow List** pattern approves it. The policy mapped to the project is checked first, then the workspace, then System.
5. Otherwise the ticket's default action applies: **Approve All** approves, **Reject All** rejects, and **Require Approval** asks the user.

This means:

* An admin block wins over everything a ticket allows, including **Approve All** and a server's auto-approved tools.
* An admin allow applies even on a ticket set to **Reject All**, unless a block matches.
* Auto-approved tools that match an admin block or a ticket rejected pattern are removed from the auto-approved list before the agent uses them, including tools auto-approved with a wildcard.
* Blocks also apply to approval requests that are already pending.
* If the policy can't be read, or a block pattern takes too long to evaluate, the call is rejected rather than allowed. If the policy can't be resolved, no tools are auto-approved for that turn.
* If several tools are requested together and one is blocked, the blocked tool is rejected and the others are not approved automatically.
* When a rejection comes from a rule, the message names the rule that caused it: the admin policy level or the ticket's default action.

The ticket's MCP dialog shows the inherited admin rules to every user, so people can see what an administrator has allowed or blocked.

![Ticket MCP Tool Approval Settings dialog showing the inherited admin policy rules](../../.gitbook/assets/armor-access-control-mcp-tool-policy-ticket-mcp-tool-approval-settings-dialog.png)

With no policies mapped, MCP approval works as before.

For the same idea applied to shell commands, see [Command Policy](command-policy.md).

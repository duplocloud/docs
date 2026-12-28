---
description: Control who can use the platform, what they can do, and which workspaces and scopes they can reach.
---

# Access Control

Access Control decides who can sign in to DuploCloud AI Suite, which workspaces they can open, and what they can do there. Administrators manage it under **Administration → Access Control**.

## How access works

Four things work together:

| Building block | What it does | Example |
| --- | --- | --- |
| [Workspace](../workspaces.md) | A separate space where a team works | `apps` |
| [Scope](../providers/README.md) | Access to one cluster or cloud account, attached to the workspaces that need it | `apps-prod` |
| [Permission set](permission-sets.md) | Rules that say which workspaces and resources a person can use, and what they can do with them | `apps-developers` |
| [Group](user-groups.md) | A bundle of permission sets you give to several people at once | Apps developers |

A user gets access from the permission sets assigned to them directly and from the ones in their groups. The rules from all of those sets are combined:

* **No rule means no access.** You don't need to block what you never allowed.
* **Deny always wins**, even when another set allows the same thing.
* **Administrators skip permission sets.** They can do everything in every workspace.

For the full rules, see [How access is decided](permission-sets.md#how-access-is-decided). For a worked example with several teams, see [Plan Access for Your Teams](plan-access.md).

## Roles

Every user has one of two roles:

| Role | What it means |
| --- | --- |
| **User** | Can do only what their permission sets allow |
| **Administrator** | Can do everything, and manages the platform. See [What only an administrator can do](users.md#what-only-an-administrator-can-do). |

## The Admin Workspace

The **Admin Workspace** is a built-in workspace for work that belongs to the whole platform instead of one team. Some agents keep their data there and appear under **Administration**.

Only administrators can reach it by default. To give someone else access, add a rule to a permission set that names the Admin Workspace itself. A rule that allows all workspaces doesn't include it.

## In this section

**Plan and grant access**

* [Plan Access for Your Teams](plan-access.md): a worked example with two business units
* [Permission Sets](permission-sets.md): create the rules
* [Users](users.md): add people and service accounts
* [User Groups](user-groups.md): give several people the same access

**Sign in**

* [Identity Providers](identity-providers.md): single sign-on and passwords
* [Azure AD & Okta User Sync](azure-ad-okta-user-sync.md): create and remove users from your directory
* [User Tokens](user-tokens.md): API tokens for scripts
* [OIDC Trusts](oidc-trusts.md): let a pipeline sign in without a stored token

**Limit what agents can do and spend**

* [Quotas](quotas.md): spending limits
* [AI Guardrails](ai-guardrails.md): the controls on every agent action
* [Command Policy](command-policy.md): which commands agents can run
* [Network Egress](network-egress.md): which hosts agents can reach

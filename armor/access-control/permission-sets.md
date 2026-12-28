---
description: Create reusable bundles of access rules that allow or deny workspaces and resources, then attach them to users or groups.
---

# Permission Sets

This document explains how to create a new Permission Set in the DuploCloud AI Suite Access Control panel.

A permission set is a reusable bundle of access rules. It isn't tied to a workspace by itself — you attach it to a user or a group (see [User Groups](user-groups.md)) and define, inside the set, which workspaces and resources it allows or denies.

To decide which sets your teams need, start with [Plan Access for Your Teams](plan-access.md).

***

## Prerequisites

* Access to the DuploCloud AI Suite admin panel
* Admin permissions on the Access Control section

***

## Step 1 — Navigate to Access Control

Go to **Administration → Access Control** in the left-hand navigation. The page opens on the **Permissions** tab by default, which lists all existing permission sets.

![Step 1 — Permissions tab](../../.gitbook/assets/permission-sets-step-01-list.png)

***

## Step 2 — Click "Add"

In the top-right corner, click the **+ Add** button. The Add Permission Set page opens with a **Name** field, a **Description** field, and a **Resource Access** panel — a tree of every workspace, and everything underneath each workspace (clusters, environments, networks, projects, and so on).

![Step 2 — Add Permission Set page](../../.gitbook/assets/permission-sets-step-02-add-empty.png)

The toolbar above the tree has shortcuts for bulk edits — **Grant all**, **Deny all**, **Clear all** — plus **Collapse all** and a resource search box.

***

## Step 3 — Enter a Name

Click the **Name** field and type a name for the permission set.

![Step 3 — Name filled](../../.gitbook/assets/permission-sets-step-03-name-filled.png)

***

## Step 4 — Enter a Description

Click the **Description** textarea and describe the purpose of this permission set.

![Step 4 — Description filled](../../.gitbook/assets/permission-sets-step-04-description-filled.png)

***

## Step 5 — Select a Resource

Click a resource in the tree. In this example, a workspace. Selecting it opens a detail panel on the right with that resource's access settings — this panel is where scope and resource access are now configured (this replaced the old "Add Workspace Permission" modal).

By default a resource is set to **Inherit**, meaning it carries no rule of its own and falls back to whatever an ancestor resource (or the absence of one) decides.

![Step 5 — Resource selected](../../.gitbook/assets/permission-sets-step-05-workspace-selected.png)

***

## Step 6 — Set Access to Allow

Click **Allow** in the detail panel. Three sets of controls appear:

| Axis | Purpose |
|------|---------|
| Verbs | **GET** (view), **POST** (create), **PUT** (edit), **DELETE** (delete), or **ALL** for all four |
| Scopes | Workspace-level only — which cloud/Kubernetes scopes in this workspace the rule covers |
| Actions | Named actions (e.g. `aws.jit`) grantable on this resource or its subtree |

![Step 6 — Allow mode](../../.gitbook/assets/permission-sets-step-06-allow-mode.png)

**Scopes only appear on a workspace node** — a scope belongs to a workspace, so this control has no effect on a rule set lower in the tree (a cluster, a network, etc.).

Each of the three controls is separate:

* **ALL doesn't include actions.** It covers the four verbs only. Select named actions under **Actions**.
* **A rule can have scopes and no verbs.** On a workspace, this lets people use the scopes without giving them rights on the workspace itself.

**Applies to everything under it** extends an Allow rule to everything below the resource, including items added later. Leave it off to allow only the resource you selected.

***

## Step 7 — Choose Scopes

Check the individual scopes this rule should cover, or check **All scopes** to cover every scope in the workspace — including ones added to the workspace later.

![Step 7 — Scopes selected](../../.gitbook/assets/permission-sets-step-07-scopes-selected.png)

***

## Step 8 — Deny Access to a Specific Resource

Allow and Deny rules can be combined in the same permission set at different points in the tree. Expand the workspace and select a resource type underneath it — in this example, **Cluster** — then click **Deny** and select **ALL** verbs.

![Step 8 — Deny on a subtree](../../.gitbook/assets/permission-sets-step-08-deny-subtree.png)

A Deny rule always covers that resource's entire subtree, and **Deny takes precedence over Allow** wherever the two overlap. In this example the permission set grants the workspace's two scopes but blocks every cluster inside it — a common pattern for an "ops access, no cluster access" role.

***

## Step 9 — Submit the Form

Review the completed permission set — the **Resource Access** heading shows a running count of allow/deny rules — then click **Create Permission Set**. A green **Success** toast confirms it was saved.

![Step 9 — Success toast](../../.gitbook/assets/permission-sets-step-09-success-toast.png)

***

## Step 10 — Verify in the List

The new permission set appears in the Permissions table with its workspace and grant counts.

![Step 10 — Final permissions list](../../.gitbook/assets/permission-sets-step-10-final-list.png)

***

## How access is decided

A user's access is the sum of every permission set they have, whether it was assigned directly or through a group. For each request, the platform checks the rules in this order:

1. **Deny.** If any set denies it on this resource or anything above it, the request is refused.
2. **Allow.** If any set allows it on this resource, or on something above it with **Applies to everything under it** turned on, the request goes through.
3. **No rule.** Anything else is refused.

Allowing a resource also lets the user open the workspace and any other levels above it, so they can navigate to it. It doesn't show them the other items there.

Administrators skip these checks. To test a permission set, sign in as a user with the **User** role.

### Tickets

Rules on an agent's resources protect that agent's pages and data. They don't limit what someone can ask for in a [ticket](../tickets.md). For tickets, the platform checks that the user can open the workspace and is allowed to use every scope on the ticket. Without all of them, they can't open the ticket. Give each person only the scopes their work needs.

***

## Default permission sets

The platform creates a permission set named `default-workspace-<workspace-name>` for each workspace. It allows everything in that workspace: all verbs, all actions and all scopes, including scopes added later.

{% hint style="warning" %}
Sets add up, so a user who has the default set gets full access to the workspace even if their other sets are narrower. To limit someone, remove the default set from them and from their groups. If they must keep it, add another set that denies what they shouldn't use.
{% endhint %}

You can't edit or delete a default set, but you can [clone](#clone-a-permission-set) it and narrow the copy. The [Admin Workspace](README.md#the-admin-workspace) has no default set.

***

## How Scopes Relate to Imported Clusters and Networks

A permission set's **Scopes** control decides which cloud/Kubernetes scopes a *user* is allowed to invoke — for example, to request just-in-time AWS credentials or look up cluster details. It's checked only against rules set directly on a Workspace node.

This is a different thing from a resource's own **scope binding** — the cloud credential a specific Cluster or Network was created or imported with (for example, a cluster's own `scopeId`, the credential it uses to talk to its cloud account). That binding lives on the resource itself, lives outside the permission-set tree, and isn't something a permission set grants or inherits. A cluster doesn't "inherit" a scope from a permission set, and a permission set doesn't change which scope a cluster or network was provisioned with — it only controls whether the signed-in user is allowed to use a given scope at all.

***

## Clone a permission set

To start from an existing set, open the row's **⋮** menu in the Permissions list (or the set's own page) and click **Clone**. The Add form opens with the source's description and every rule filled in, and a name like `copy-of-<source>`. Change what you need and submit. The source set isn't changed, and group assignments aren't copied.

You can clone the auto-created default sets too, even though they can't be edited or deleted. The clone's description reads "Based on <name>". A set's name can't start with `default-workspace-`, because that prefix is reserved for auto-created sets.

***

## Assigning This Permission Set to a User

Creating a permission set doesn't assign it to anyone. To attach it to a user or a group of users, see [User Groups](user-groups.md).

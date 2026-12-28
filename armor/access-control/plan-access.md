---
description: Follow a worked example to set up workspaces, scopes and permission sets for several teams that share one platform.
---

# Plan Access for Your Teams

When several teams share one platform, you need to decide who can see what, who can change it, and who can touch production. This page works through one example. Use it to plan your own setup before you create any [permission sets](permission-sets.md).

## The example

An IT organization has two business units. **Apps BU** builds and runs business applications. **Data BU** builds and runs data pipelines and reports.

| | Apps BU | Data BU |
| --- | --- | --- |
| **People** | Developers, DevOps, Support | Data engineers, DevOps |
| **Agents both use** | Namespace, Database | Namespace, Database |
| **Agents only they use** | App Deployment | Data Pipeline |
| **Clusters** | `apps-nonprod`, `apps-prod` | `data-nonprod`, `data-prod` |
| **Cloud accounts** | `apps-aws-nonprod`, `apps-aws-prod` | `data-aws-nonprod`, `data-aws-prod` |

The agent names are examples. Sam is a developer in Apps BU.

***

## 1. Give each team its own workspace

Create one [workspace](../workspaces.md) for each business unit, and attach only that unit's scopes.

| Workspace | Scopes to attach |
| --- | --- |
| `apps` | `apps-nonprod`, `apps-prod`, `apps-aws-nonprod`, `apps-aws-prod` |
| `data` | `data-nonprod`, `data-prod`, `data-aws-nonprod`, `data-aws-prod` |

People can open a workspace only if one of their permission sets allows something in it. Sam's set covers only `apps`, so `data` stays closed. Nobody can use Data BU's clusters from `apps`, because those scopes aren't attached to it.

Both workspaces can use the same agent. If the agent has settings for each workspace, use them for differences such as size limits.

***

## 2. Allow only the work each team does

Agents are available in every workspace, so the permission set decides who can use each one. List what people need and leave the rest out.

**Permission set `apps-developers`**

| Resource | Access | Verbs | Scopes |
| --- | --- | --- | --- |
| `apps` (the workspace) | Allow | None | `apps-nonprod`, `apps-aws-nonprod` |
| `apps` → Namespace | Allow | GET, POST | |
| `apps` → Database | Allow | GET, POST | |
| `apps` → App Deployment | Allow | GET, POST, PUT | |

**Permission set `data-engineers`**

| Resource | Access | Verbs | Scopes |
| --- | --- | --- | --- |
| `data` (the workspace) | Allow | None | `data-nonprod`, `data-aws-nonprod` |
| `data` → Namespace | Allow | GET, POST | |
| `data` → Database | Allow | GET, POST | |
| `data` → Data Pipeline | Allow | GET, POST, PUT | |

The workspace rule has no verbs on purpose. It lets people use the scopes without giving them rights on the workspace itself.

Data Pipeline isn't in `apps-developers`, and that is what keeps Sam out of it:

| Sam tries to | Result |
| --- | --- |
| Create a namespace in `apps` | Works |
| Open Data Pipeline in `apps` | The list is empty |
| Create a pipeline in `apps` | Refused |
| Open the `data` workspace | Refused |

{% hint style="warning" %}
Check who has the workspace's [default permission set](permission-sets.md#default-permission-sets). It allows everything in the workspace, so Sam could use Data Pipeline with it.
{% endhint %}

If someone must keep the default set, add a second set that denies what they shouldn't use. For example, `apps-no-data-pipeline` with one rule: `apps` → Data Pipeline, **Deny**, ALL.

An agent can have more than one resource in the tree. Add a rule for each one people need.

***

## 3. Decide who can view, create and delete

Give each role its own permission set, with different verbs on the same resources. In Apps BU, Support only looks, developers create, and DevOps can also delete.

**Permission set `apps-support`**

| Resource | Access | Verbs |
| --- | --- | --- |
| `apps` → Namespace | Allow | GET |
| `apps` → Database | Allow | GET |
| `apps` → App Deployment | Allow | GET |

Support gets no scopes because it only views records. If an agent's pages read live data from a cluster, add that cluster's scope.

**Permission set `apps-devops`**

| Resource | Access | Verbs | Scopes |
| --- | --- | --- | --- |
| `apps` (the workspace) | Allow | None | All four `apps` scopes |
| `apps` → Namespace | Allow | ALL | |
| `apps` → Database | Allow | ALL | |
| `apps` → App Deployment | Allow | ALL | |

ALL covers only the four verbs. If a resource has named actions, such as an approval, select those under **Actions** too.

***

## 4. Keep production for DevOps

Production and non-production scopes are both attached to the workspace. The permission set decides who can use which:

| Permission set | Non-production scopes | Production scopes |
| --- | --- | --- |
| `apps-developers` | Yes | No |
| `apps-devops` | Yes | Yes |
| `data-engineers` | Yes | No |
| `data-devops` | Yes | Yes |

Create `data-devops` the same way as `apps-devops`, with the `data` workspace, its four scopes, and Namespace, Database and Data Pipeline.

{% hint style="info" %}
**When to use a separate production workspace.** Scopes limit which clusters and accounts people can use. They don't hide records: anyone with GET on a resource type sees all of its items in that workspace. To hide production items, or to give people different verbs in production, create a separate workspace for it.
{% endhint %}

The platform checks scopes for tickets, live cluster views and temporary cloud credentials. If you build an agent whose own pages use scopes, add that check to the agent.

***

## 5. Give someone extra access for a while

Sam joins Data BU for a month. Permission sets add up, and each rule names its workspace, so you don't need a new set. Add Sam to the Data engineers [group](user-groups.md#add-users), and remove them when the month is over. Sam keeps the same access in `apps`.

If the group is **Managed by IdP**, change its members in your directory instead. See [Azure AD & Okta User Sync](azure-ad-okta-user-sync.md).

***

## 6. Tidy the menu

Once permissions are set, you can hide menu links a team doesn't use. In each workspace's settings, set [**Hidden Menu Items**](../settings.md#hidden-menu-items). For example, hide Data Pipeline in `apps` and App Deployment in `data`.

Hiding a link doesn't block access. People can still open the page by its URL if their permission sets allow it.

***

## The finished setup

| Permission set | Namespace | Database | App Deployment | Data Pipeline | Scopes |
| --- | --- | --- | --- | --- | --- |
| `apps-support` | GET | GET | GET | None | None |
| `apps-developers` | GET, POST | GET, POST | GET, POST, PUT | None | Apps non-production |
| `apps-devops` | ALL | ALL | ALL | None | All Apps scopes |
| `data-engineers` | GET, POST | GET, POST | None | GET, POST, PUT | Data non-production |
| `data-devops` | ALL | ALL | None | ALL | All Data scopes |

The `apps` sets apply only in the `apps` workspace, and the `data` sets only in `data`.

Create a [group](user-groups.md) for each set and add people to the groups.

## Test it

Sign in as a user with the **User** role and try what each team should and shouldn't be able to do. Don't test as an administrator, because administrators skip permission sets.

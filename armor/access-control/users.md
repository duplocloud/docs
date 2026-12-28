---
description: Add users to the platform and give them roles and access.
---

# Users

This document explains how to create a new user in the DuploCloud AI Suite Access Control panel.

{% hint style="info" %}
A user provisioned via [Azure AD & Okta User Sync](azure-ad-okta-user-sync.md) shows a lock badge here and can't be edited or deleted manually — their access is managed from the directory instead.
{% endhint %}

***

## Prerequisites

* Access to the DuploCloud AI Suite admin panel
* Admin permissions on the Access Control section
* At least one [Permission Set](permission-sets.md) or [Permission Set Group](user-groups.md) to assign, unless the user will be an Administrator

***

## Step 1 — Navigate to Access Control

Go to **Administration → Access Control** in the left-hand navigation, then click the **User** tab. This shows a table of all existing users with their display name, email, role, and last login.

![Step 1 — Users list](../../.gitbook/assets/users-step-01-list.png)

***

## Step 2 — Click "Add"

In the top-right corner, click the **+ Add** button. The Add User page opens with **Email**, **Display Name**, **Role**, **Permission Set Groups**, and **Permission Sets** fields.

To create an identity for a pipeline rather than a person, turn on **Service account** at the top of the form. A service account can't sign in interactively, and its name can't be changed later. [OIDC trusts](oidc-trusts.md) act as a service account.

![Step 2 — Add User form](../../.gitbook/assets/users-step-02-add-empty.png)

***

## Step 3 — Enter the Email Address

Click the **Email** field and type the user's email address.

![Step 3 — Email entered](../../.gitbook/assets/users-step-03-email-filled.png)

***

## Step 4 — Enter the Display Name

Click the **Display Name** field and type the user's name.

![Step 4 — Display name filled](../../.gitbook/assets/users-step-04-displayname-filled.png)

***

## Step 5 — Set the Role

The **Role** dropdown defaults to **User**. Choose **Administrator** only to grant full access — administrators get every permission implicitly, so the Permission Set Groups and Permission Sets fields are hidden once that role is selected.

Give the Administrator role to as few people as you can. See [What only an administrator can do](#what-only-an-administrator-can-do).

***

## Step 6 — Select Permission Set Groups and/or Permission Sets

A non-administrator user needs at least one of these two fields filled:

* **Permission Set Groups** — bundles of permission sets this user inherits. See [User Groups](user-groups.md).
* **Permission Sets** — permission sets granted directly to this user, in addition to anything their groups carry.

![Step 6 — Groups selected](../../.gitbook/assets/users-step-05-groups-selected.png)

![Step 6b — Permission sets selected](../../.gitbook/assets/users-step-06-permissionsets-selected.png)

A user who is a member of an identity-provider-synced group has that group membership managed by the sync job — editing it here will be overwritten on the next sync cycle. Permission sets granted directly are not touched by sync and stay editable either way.

***

## Step 7 — Submit the Form

Review the completed form, then click **Create User**. A green **Success** toast confirms the user was saved, and the new user appears at the top of the Users table with their role badge.

![Step 7 — Final users list](../../.gitbook/assets/users-step-07-final-list.png)

***

## What only an administrator can do

These tasks come with the **Administrator** role. Permission sets cover everyone else's daily work.

| Area | What administrators do | Where in Administration |
| --- | --- | --- |
| **People** | Add users, change roles, set up sign-in | **Access Control** |
| **Permissions** | Create permission sets and groups, and assign them | **Access Control** |
| **Workspaces** | Create workspaces and attach scopes | **Workspaces** |
| **Scopes** | Connect clusters and cloud accounts, and create scopes for them | **Settings → Providers** |
| **Agents** | Install, deploy, update and remove agents | **Marketplace** |
| **Pipelines** | Let a pipeline sign in without a stored token | **Access Control → OIDC Trusts** |
| **AI setup** | Choose models, personas, skills and MCP servers | **LLM Settings** and **Settings** |
| **Limits** | Set spending limits, and control which commands agents run and which hosts they reach | **Access Control** and **LLM Settings → Agent Policies** |
| **Oversight** | Review the audit trail, faults and costs | **Analytics** |

Some agents add their own pages under **Administration**. You can give other users access to those with a permission set on the [Admin Workspace](README.md#the-admin-workspace).

***

## Reset a user's password

This applies when [**Sign in with Password**](identity-providers.md#password-sign-in) is turned on. Otherwise the password options don't appear.

### Give a new user a temporary password

In the Add User form, turn on **Set temporary password**, then click **Create User**.

![Set temporary password in the Add User form](../../.gitbook/assets/users-step-08-add-user-temporary-password.png)

The **Temporary password** window shows the password once, with the user's email, the sign-in URL, and when the password expires. Use **Copy all details**, share them with the user securely, then click **Done**. The user must choose their own password the first time they sign in.

![Temporary password window](../../.gitbook/assets/users-step-09-temporary-password.png)

### Reset an existing user's password

Open the user and choose **Actions → Reset Password**. The **Reset password** window shows the user's current password status:

* **Password**: **Not set**, **Temporary**, **Expired** or **Set**
* **Expires**: when a temporary password stops working
* **Next sign-in**: whether the user must choose a new password, or can't sign in until the password is reset
* **Locked until**: shown when too many wrong passwords have locked the account

![Reset password window](../../.gitbook/assets/users-step-10-reset-password.png)

Click **Reset password**. The user is signed out of every session, and a new temporary password appears in the **Temporary password** window, shown once. The user must choose their own password at their next sign-in.

You can also reset a password from the user's **Edit** page, which shows the password status next to the button. For a user with no password yet, the button is **Set temporary password**.

Resetting your own password signs you out right away.

How long a temporary password lasts, and when accounts lock, is set in the [password policy](identity-providers.md#set-the-password-policy).

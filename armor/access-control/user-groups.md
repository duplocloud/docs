---
description: Group permission sets so you can give several users the same access at once.
---

# User Groups

This document explains how to create a new Permission Set Group in the DuploCloud AI Suite Access Control panel. A group is a named, reusable bundle of permission sets — creating one does not, by itself, add any users to it.

***

## Prerequisites

* At least one permission set already created (e.g. `QA-Test-Permission-Set`) — see [Permission Sets](permission-sets.md)
* Admin permissions on the Access Control section

***

## Step 1 — Navigate to the Group Tab

Go to **Administration → Access Control** in the left-hand navigation, then click the **Group** tab. This lists all existing groups and how many permission sets each one carries.

![Step 1 — Group tab](../../.gitbook/assets/groups-step-01-access-control.png)

***

## Step 2 — Click "Add"

In the top-right corner, click the **+ Add** button. The Add Permission Set Group page opens with **Name**, **Description**, and **Permission Sets** fields.

![Step 2 — Add Group form](../../.gitbook/assets/groups-step-02-add-empty.png)

***

## Step 3 — Enter a Group Name

Click the **Name** field and type a name for the group.

![Step 3 — Name filled](../../.gitbook/assets/groups-step-03-name-filled.png)

***

## Step 4 — Enter a Description

Click the **Description** textarea and describe the group's purpose.

![Step 4 — Description filled](../../.gitbook/assets/groups-step-04-description-filled.png)

***

## Step 5 — Select One or More Permission Sets

Click the **Permission Sets** dropdown. Type to filter, then select every permission set this group should grant. You can select more than one.

![Step 5 — Permission set selected](../../.gitbook/assets/groups-step-05-permissionsets-selected.png)

***

## Step 6 — Submit the Form

Review the completed group, then click **Create Group**. A green **Success** toast confirms the group was saved.

![Step 6 — Success toast](../../.gitbook/assets/groups-step-06-success-toast.png)

***

## Step 7 — Verify the Group in the List

The new group appears in the Groups table with its permission-set count.

![Step 7 — Final groups list](../../.gitbook/assets/groups-step-07-final-list.png)

***

## Managing a Group's Users

Click a group's name in the list to open it. The header shows how many permission sets and users it has, and the page has two tabs: **Permission Sets** and **Users**. The **Users** tab lists the group's members with their display name and email.

![A group's Users tab](../../.gitbook/assets/groups-v100-step-01-users-tab.png)

### Add users

On the **Users** tab, click **+ Add User**. In the **Add User to Group** dialog, pick one or more users from the **Users** list (type to search by name or email), then click **Add**.

![Add User to Group dialog](../../.gitbook/assets/groups-v100-step-02-add-user.png)

You can also add a user to groups from the user's own page: select the groups in the **Permission Set Groups** field of the user's Add or Edit form. See [Users](users.md).

### Remove a user

On the **Users** tab, open the **⋮** menu on the user's row and choose **Remove**, then confirm. The user loses the access the group's permission sets gave them; their other groups and permission sets are unchanged.

![Remove a user from the group](../../.gitbook/assets/groups-v100-step-03-remove.png)

{% hint style="info" %}
A group synced from an identity provider (see [Azure AD & Okta User Sync](azure-ad-okta-user-sync.md)) is marked **Managed by IdP**. Its members come from the sync job, so **Add User** and **Remove** aren't offered for it, and it can't be edited or deleted here.
{% endhint %}

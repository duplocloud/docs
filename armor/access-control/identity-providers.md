---
description: Choose how people sign in to the portal, set up single sign-on providers, and set the password policy.
---

# Identity Providers

The **Identity Providers** tab controls how people sign in to the portal. You can turn on built-in email and password sign-in, single sign-on through Google, Microsoft, Keycloak or Okta, or several at once.

{% hint style="info" %}
The **Identity Providers** tab appears only for administrators, and only in standalone AI Suite deployments. When the AI Suite runs integrated with the DuploCloud platform, sign-in is managed by the platform instead.
{% endhint %}

## Prerequisites

* The **Administrator** role
* For a single sign-on provider: an app registered with that provider, and its client ID and client secret

***

## The Identity Providers tab

Go to **Administration → Access Control** and click the **Identity Providers** tab.

![Identity Providers tab](../../.gitbook/assets/identity-providers-step-01-providers.png)

The cards at the top show how many sign-in methods are working and which ones, and the password policy in effect: the minimum password length, how long a temporary password lasts, and when an account locks.

The table lists each sign-in method:

| Provider | Type |
| --- | --- |
| **Sign in with Password** | Email and password, built in |
| **Google** | Single sign-on |
| **Microsoft** | Single sign-on |
| **Keycloak** | Single sign-on |
| **Okta** | Single sign-on |

For each one you see whether it's switched on, its status, and where its credentials come from:

* **Built in**: password sign-in needs no credentials
* **From deployment settings**: set when the platform was installed
* **Saved here**: entered on this tab
* **Not set up**: no credentials yet. The provider can't be used until you add them.

**Your session** marks the method you're signed in with now.

***

## Set up a single sign-on provider

1. Click **Set up** (or **Edit**) next to the provider. The credentials window opens.

   ![Okta credentials](../../.gitbook/assets/identity-providers-step-03-okta-credentials.png)
2. Enter the provider's details. **Client ID** is required for every provider. Each provider also asks for its own fields:

   | Provider | Fields |
   | --- | --- |
   | **Google** | Client ID, client secret |
   | **Microsoft** | Client ID, tenant ID, authority, allowed tenant IDs, Microsoft OAuth base URL, client secret |
   | **Keycloak** | Client ID, host, realm, authority, client secret |
   | **Okta** | Client ID, domain, client secret, Okta sync API token |

   Addresses must start with `https://`. A saved secret is never shown again. Leave the field blank to keep it.
3. Click **Check addresses** to test the addresses you typed. This doesn't save anything and doesn't check the secret.
4. Click **Save credentials**. If the platform runs more than one replica, the others pick up the change within 30 seconds.

Saving doesn't turn the provider on. Switch it on in the **Enabled** column once you've tested that sign-in works.

For Microsoft and Okta, the window also shows whether **User provisioning** is on. That's directory sync, set at install time. See [Azure AD & Okta User Sync](azure-ad-okta-user-sync.md).

{% hint style="info" %}
**Okta orgs that require PKCE.** From v1.0.1, Okta sign-in uses PKCE automatically, so it works with Okta apps that have **Require PKCE as additional verification** turned on. There's nothing to configure. PKCE needs a secure connection, so a portal served over plain `http://` signs in without it, and an Okta app that requires PKCE will refuse those sign-ins. Serve the portal over HTTPS if your Okta app requires PKCE.
{% endhint %}

If a provider's credentials were saved on this tab, **Use deployment settings** forgets them so the install-time settings apply again. If the deployment has none, the provider stops working until you set it up again.

***

## Turn sign-in methods on and off

Use the switch in the **Enabled** column.

* At least one sign-in method must stay on. The switch for the last working method is locked.
* When you turn off a method, the portal asks you to confirm. It warns you if it's the method your current session uses.
* When you turn on a single sign-on provider while **Sign in with Password** is still on, the portal suggests testing SSO sign-in in another browser session first. Once it works, you can turn password sign-in off.

***

## Password sign-in

**Sign in with Password** lets people sign in with their email address and a password, with no identity provider. Users don't choose their first password. An administrator sets a temporary one from the user's page, and the user must choose their own the first time they sign in. See [Reset a user's password](users.md#reset-a-users-password).

### Set the password policy

Click **Edit policy** on the **Sign in with Password** row.

![Password policy](../../.gitbook/assets/identity-providers-step-02-password-policy.png)

| Setting | What it does | Allowed values |
| --- | --- | --- |
| **Minimum length** | Shortest password a user can choose | 8 to 128 characters |
| **Temporary password lasts** | How long a temporary password works before an administrator has to reset it again | 1 to 8,760 hours |
| **Lock after** | Wrong passwords in a row before the account locks | 1 to 1,000 tries |
| **Lock for** | How long a locked account stays locked | 1 to 525,600 minutes |

The summary under the fields shows the policy as you type. Click **Save policy**. The policy applies only to **Sign in with Password**.

### Password rules

Besides the minimum length, a new password:

* can be at most 128 characters
* can't be a commonly used password
* can't be the user's email address
* must be different from the current password

Users change their own password from their profile, under **Change Password**. Changing it signs out their other sessions.

***

## Related

* [Users](users.md)
* [Azure AD & Okta User Sync](azure-ad-okta-user-sync.md)
* [Sign-in settings](../settings.md#sign-in-settings)

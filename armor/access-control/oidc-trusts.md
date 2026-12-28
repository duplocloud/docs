---
description: Let CI pipelines exchange their own OIDC token for a short-lived API token, so no long-lived token is stored as a pipeline secret.
---

# OIDC Trusts

An OIDC trust lets a CI pipeline, such as GitHub Actions or Azure DevOps, call the platform's API without a stored API token. The pipeline asks its own platform for a short-lived identity token, then exchanges it for a platform API token that expires within the hour. Nothing long-lived sits in the pipeline's secrets.

Each trust says which tokens it accepts: the issuer, the audience, and conditions on the token's claims, such as the repository it came from. A token that doesn't match is refused.

## Prerequisites

* The **Administrator** role
* A **service account** for the pipeline to act as. Create one under **Administration → Access Control → User** with **Add**: turn on **Service account**, give it a name such as `github-deployer`, and grant it only the permission sets the pipeline needs. A pipeline that [deploys agents](#deploy-agents-from-a-pipeline) needs the **Administrator** role instead. See [Users](users.md).

***

## The OIDC Trusts tab

Go to **Administration → Access Control** and click the **OIDC Trusts** tab. The cards at the top show how many trusts there are and from which providers, and how many are enabled or disabled. The table lists each trust's name, provider, issuer, the service account it acts as, its token lifetime, and its status.

![OIDC Trusts tab](../../.gitbook/assets/oidc-trusts-step-01-list.png)

***

## Add a trust

Click **Add Trust**. The form has five sections.

### Provider

![Add OIDC Trust form](../../.gitbook/assets/oidc-trusts-step-02-add-provider.png)

* **Provider template**: the CI platform the tokens come from. The template fills in the issuer and suggests conditions.

  | Template | Issuer | Binding claims |
  | --- | --- | --- |
  | **GitHub Actions** | `https://token.actions.githubusercontent.com` | `repository_owner_id`, `repository_id` |
  | **Azure DevOps / Microsoft Entra ID** | `https://login.microsoftonline.com/<tenant-id>/v2.0`, or the Entra v1 or legacy Azure DevOps issuer | `sub` |
  | **GitLab.com** | `https://gitlab.com` | `project_id`, `namespace_id` |
  | **Buildkite** | `https://agent.buildkite.com` | `organization_id`, `pipeline_id` |
  | **HCP Terraform** | `https://app.terraform.io` | `terraform_organization_id`, `terraform_workspace_id` |
  | **Google Cloud** | `https://accounts.google.com` | `sub` |
  | **Generic OIDC** | Any `https` issuer with an OIDC discovery document | `sub` |

  For self-managed GitLab or Terraform Enterprise, use **Generic OIDC**.
* **Name**: lowercase letters, digits and hyphens, 2 to 63 characters. It becomes part of the token URL, `/v3/auth/oidc/<name>/token`, and can't be changed later.
* **Description** _(optional)_ and **Enabled**

### Issuer and keys

* **Issuer URL**: the token issuer. It must be an `https` URL that matches the template.
* **Audience**: the token's `aud` claim must contain this value. It defaults to the portal's address. The pipeline asks for its token with this audience.
* **Signing keys**: where the platform gets the issuer's public keys to check token signatures.
  * **Issuer discovery** _(default)_: read from the issuer's `/.well-known/openid-configuration`
  * **JWKS URL**: for issuers without a discovery document
  * **Paste JWKS**: for private issuers the platform can't reach. Update it when the issuer rotates its keys.

### Claim conditions

Conditions decide which tokens from the issuer are accepted. All conditions must pass.

![Claim conditions and Access](../../.gitbook/assets/oidc-trusts-step-03-add-conditions.png)

Each condition names a claim and an operator:

* **equals**
* **is any of** (up to 50 values)
* **matches (glob \*)**
* **contains (array claim)**, for claims that hold a list

At least one condition must match a **binding claim** exactly, with **equals** or **is any of**. Binding claims identify who owns the pipeline, by IDs that can't be re-registered by someone else, such as GitHub's `repository_owner_id`. The form marks them, and won't let you use a glob on them.

For **Generic OIDC**, match `sub` exactly, or add at least two exact conditions.

{% hint style="warning" %}
Match on IDs, not names. Organization, user and repository names can be re-registered after they're deleted, so a condition on a name could later accept someone else's pipeline. **Test configuration** warns you when a condition uses one of these claims.
{% endhint %}

Add more conditions to narrow it down, for example `environment` **equals** `production` for GitHub Actions.

### Access

* **Act as service account**: issued tokens have this service account's permissions.
* **Token lifetime (minutes)**: how long an issued token lasts, from 5 to 60 minutes. The default is 15.

### Test configuration

Click **Test configuration** to dry-run the trust before you save it. It runs every save check and fetches the issuer's signing keys. Nothing is saved.

![Test configuration result](../../.gitbook/assets/oidc-trusts-step-04-test-result.png)

To check a real token against the conditions, paste a token from a pipeline run, or its decoded claims, into **Sample token or claims** first. The result shows each check and condition as **Pass** or **Fail**, with the reason.

Click **Create Trust** to save.

***

## View a trust

Choose **View** from a trust's row menu. The page shows the provider, the service account it acts as, the token lifetime and the number of conditions, with three tabs:

* **Configuration**: the issuer, audience, signing keys, token URL and conditions

  ![OIDC trust page](../../.gitbook/assets/oidc-trusts-step-05-view.png)
* **Test configuration**: the same dry run as in the form
* **Pipeline setup**: a ready-made step for the pipeline, filled in with this trust's audience and token URL

  ![Pipeline setup](../../.gitbook/assets/oidc-trusts-step-06-pipeline-setup.png)

A trust with no conditions can't issue tokens. Edit it to add one.

***

## Use a trust in a pipeline

Copy the step from the trust's **Pipeline setup** tab. For GitHub Actions it looks like this:

{% code overflow="wrap" %}
```yaml
permissions:
  id-token: write
  contents: read
steps:
  - name: Get Helpdesk token
    run: |
      ID_TOKEN=$(curl -sS -H "Authorization: Bearer $ACTIONS_ID_TOKEN_REQUEST_TOKEN" "$ACTIONS_ID_TOKEN_REQUEST_URL&audience=<audience>" | jq -r .value)
      BODY=$(jq -n --arg t "$ID_TOKEN" '{grant_type:"urn:ietf:params:oauth:grant-type:token-exchange",subject_token_type:"urn:ietf:params:oauth:token-type:jwt",subject_token:$t}')
      HD=$(curl -sS -X POST "<portal-url>/v3/auth/oidc/<trust-name>/token" -H "Content-Type: application/json" -d "$BODY" | jq -r .access_token)
      echo "::add-mask::$HD"
      echo "HELPDESK_TOKEN=$HD" >> "$GITHUB_ENV"
```
{% endcode %}

The step:

1. asks GitHub for an OIDC token with the trust's audience
2. posts it to the trust's token URL as an OAuth token exchange
3. masks the returned API token in the logs and saves it as `HELPDESK_TOKEN` for later steps

Later steps call the API with `Authorization: Bearer $HELPDESK_TOKEN`. The job needs `id-token: write` permission to get its OIDC token.

***

## Deploy agents from a pipeline

Deploying an agent is an administrator's task. With an OIDC trust, a developer can stay a normal user and let a reviewed pipeline deploy for them, and nobody has to store or share an administrator's token.

Set up the service account and the trust like this:

| Where | Setting | Example |
| --- | --- | --- |
| Service account | Name | `agent-deployer` |
| Service account | Role | **Administrator** |
| OIDC trust | Provider template | **GitHub Actions** |
| OIDC trust | Condition on `repository_id` | **equals** the ID of the agent's repository |
| OIDC trust | Condition on `environment` | **equals** `production` |
| OIDC trust | Act as service account | `agent-deployer` |
| OIDC trust | Token lifetime | 15 minutes |

In GitHub, set the `production` environment to require an approval, and don't let people approve their own changes.

The pipeline then uses the token it receives as the administrator token for the deploy step. See [Deploy Your Own Agents](../../getting-started/deploy-your-own-agents.md#from-ci).

{% hint style="danger" %}
Treat this pipeline like an administrator. Its token can do most administrator work until it expires, and an agent's code runs inside the platform. Whoever can change and approve the pipeline has that power too. Limit the trust to one repository, and review every change.
{% endhint %}

***

## What issued tokens can't do

A token issued through a trust can't make changes that would outlast it, even when the service account is an administrator. The platform refuses to let it create, change or delete:

* users, roles and passwords
* permission sets and groups
* API tokens and OIDC trusts
* identity provider settings
* provider credentials and global secrets

It can still read these, if the service account can. Workspace and project secrets aren't on the list, so a pipeline with access to them can still update them.

***

## Issued tokens

To see the tokens a trust has issued, open the trust and choose **Actions → Issued tokens**. The list shows active tokens only, with the last characters of each token, when it was issued, when it expires, and when it was last used.

![Issued tokens](../../.gitbook/assets/oidc-trusts-step-07-issued-tokens.png)

Each token expires on its own within the trust's lifetime. To cut them off early, click **Revoke all**, or disable the trust. Disabling it stops all of its tokens within 30 seconds.

***

## Edit, disable or delete a trust

From a trust's row menu, or its **Actions** menu:

* **Edit** changes anything except the name
* **Disable** stops the trust from issuing tokens and stops the tokens it already issued. **Enable** turns it back on.
* **Delete** removes the trust

***

## Related

* [Users](users.md), for service accounts
* [User Tokens](user-tokens.md), for long-lived API tokens

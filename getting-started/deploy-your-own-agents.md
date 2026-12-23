---
description: Build an agent in the DevKit and get it running in your own portal, by upload or from the DevKit or CI.
---

# Deploy Your Own Agents

You can deploy agents you build yourself to your own portal today. You build an agent in the [DevKit](install-the-devkit.md) on your machine, and the build produces one file, `agent.zip`. Builds from a DevKit older than December 2026 name it `extension.zip`. Both work the same way. Getting that file into your portal takes one of two routes:

| Route | Best for |
| --- | --- |
| [Upload it in the portal](#upload-it-in-the-portal) | A one-off install, or trying a build on a portal you don't script against |
| [Push it from the DevKit or CI](#push-it-from-the-devkit-or-ci) | Day-to-day work: every build lands in your portal, and CI can deploy on every merge |

Both load the agent without restarting the portal. Your agent stays private: only DuploCloud can list an agent in the public [Agent Marketplace](marketplace.md).

{% hint style="info" %}
A free license limits how many agents a portal can run. The [License](licensing.md) page in your portal shows your limits.
{% endhint %}

## Before you start

* A portal running in your cloud. See [Deploy Your Portal to Your Cloud](installation/README.md).
* The **Administrator** role on that portal.
* A portal that accepts unsigned agents. Portals in your cloud can require signed agents; see [Signed agents](#signed-agents).
* An agent built in the DevKit. To build one, see [Build your first extension](https://github.com/duplocloud/devkit/blob/main/docs/getting-started/build-your-first-extension.md) in the DevKit repository. To build it on its own:

  ```bash
  ./scripts/build-extension.sh extensions/<name>
  ```

  The bundle lands in `extensions/<name>/dist/agent.zip`.

***

## Upload it in the portal

{% stepper %}
{% step %}
### Open the Marketplace

In your portal, go to **Administration → Marketplace** and click **Register**.
{% endstep %}

{% step %}
### Choose the file

Choose your `agent.zip` and click **Register**.

![Register agent](../.gitbook/assets/manage-agents-step-07-register-modal.png)
{% endstep %}
{% endstepper %}

The agent loads straight away and appears under **Activated Agents**. To update it later, register a zip with a higher `version` in its `manifest.json`. For managing installed agents (disabling, deleting, and checking what each one adds), see [Agents](../armor/manage-agents.md).

***

## Push it from the DevKit or CI

The DevKit's build and deploy scripts work against your local DevKit stack by default. Point them at your portal instead with three settings in the DevKit's `.env`:

```bash
DUPLO_TARGET=remote
DUPLO_HOST=https://<your-portal-host>
DUPLO_TOKEN=<an Administrator API token for that portal>
```

* `DUPLO_HOST` is your portal's base URL, over HTTPS, with no trailing path.
* `DUPLO_TOKEN` is an API token for a user with the Administrator role. Create one from your **Profile** page. See [User Tokens](../armor/access-control/user-tokens.md).

Then build and deploy:

```bash
./scripts/build-extension.sh  extensions/<name>
./scripts/deploy-extension.sh extensions/<name>/dist/agent.zip
```

To build and deploy every agent in the repository at once, run `./scripts/build-all.sh` and then `./scripts/deploy-all.sh`. The `/duplo-extension` command in Claude Code also asks whether to build against your local stack or a remote portal. The full list of variables is under "Build and deploy target" in the DevKit's [configuration reference](https://github.com/duplocloud/devkit/blob/main/docs/configuration.md).

### From CI

Real environment variables take precedence over `.env`, so CI needs no `.env` file at all. The DevKit ships a GitHub Actions workflow, `.github/workflows/extension-ci.yml`, that builds every agent in your repository and deploys them to your portal on each push to `main`. Pull requests are only built. To use it, add two repository secrets:

* `DUPLO_HOST`: your portal's base URL
* `DUPLO_TOKEN`: an Administrator API token for that portal

The build downloads the portal's SDK from `DUPLO_HOST`, so the portal must be reachable from your CI runners. See [CI workflows](https://github.com/duplocloud/devkit/blob/main/docs/cli-reference.md#ci-workflows) in the DevKit's CLI reference.

{% hint style="warning" %}
`DUPLO_TOKEN` is an Administrator credential for your portal. Keep it in your CI's secret store, never in a committed `.env`.
{% endhint %}

***

## Publish versions as GitHub releases

The DevKit's release workflow, `.github/workflows/release.yml`, cuts a GitHub release with `agent.zip` attached each time you bump `version` in an agent's `manifest.json` and push to `main`. This suits portals run by people other than the agent's builders: the release notes say what changed, and a portal admin downloads that release's `agent.zip` and [uploads it](#upload-it-in-the-portal) when they choose to update.

***

## Which route should I use?

* **Uploading** is quickest when you have a zip in hand and want it running now. Nothing is tracked, and a portal admin repeats the upload for every new version.
* **Pushing from the DevKit or CI** suits the team building the agent. Each build replaces the running copy, and CI keeps the portal in step with `main`.
* **Publishing GitHub releases** adds versioned zips with release notes on top of either route, for admins who choose when to update.

***

## Signed agents

A portal can require every agent to be signed, and refuse one without a valid signature. A signature proves that your company built the zip and that nobody has changed it since.

Whether your portal requires signed agents is a setting on its license, **Require signed agents**:

* **Licenses for an environment** (a portal in your cloud) are issued with it **on** unless DuploCloud turns it off.
* **DevKit and trial licenses** never require signed agents.

Agents from the [Agent Marketplace](marketplace.md) are signed by DuploCloud, so they install either way.

### If your agent is refused

If your portal requires signed agents, uploading or pushing an unsigned build fails with:

{% code overflow="wrap" %}
```
Extension signature refused: signature_required. This license requires every extension to be signed.
```
{% endcode %}

The portal's **Register** dialog and the DevKit's deploy script can't send a signature yet. Until they can, ask DuploCloud to turn off **Require signed agents** for that portal. Then, in your portal, open the **License** page and click **Refresh** to pick up the change. Otherwise the portal picks it up at its next license check-in, every 6 hours by default.

### How signing works

To sign agents, your company needs:

* **A namespace**: a prefix that your agents' manifest ids must start with. Every company gets one by default, its domain reversed, so a company on `example.com` names its agents `com.example.billing` and so on. Your namespaces are listed in the [DuploCloud console](https://console.duplocloud.com) under **Agents > Signing keys**.
* **A signing key and its certificate**, created in the console under **Agents > Signing keys > New signing key**. The console shows the private key once, at creation, and DuploCloud never stores it. Store it as a CI secret.
* **Signing in CI**, with the DevKit's `.github/actions/extension-sign` action. It writes a `.sig` file next to the zip. See "Signing a build" in the DevKit's [releasing guide](https://github.com/duplocloud/devkit/blob/main/docs/releasing-extensions.md).

When a portal receives a signature, it always checks it: the certificate must come from DuploCloud and be unexpired, the publisher must be one the portal trusts, the zip must match what was signed, and the key and build must not be revoked. A signature that fails these checks is refused, even on a portal that doesn't require signing.

***

## Next steps

* [Manage installed agents](../armor/manage-agents.md)
* [Browse and buy agents from DuploCloud](marketplace.md)
* [Build your own agent, step by step](build-your-own-agent/README.md)

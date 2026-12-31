---
description: Download the DuploCloud DevKit and start building agents on your own machine.
---

# Install the DevKit

The DevKit runs the DuploCloud platform on your own machine in containers. You use it to connect your cloud accounts, ask the AI agent questions about them, and build your own agents, which load into the running platform without a restart.

The DevKit is public on GitHub at [duplocloud/devkit](https://github.com/duplocloud/devkit). Its docs are the full, step-by-step guide. This page gives you the overview and links to the right place for each step.

## What you need

* A container runtime with Compose v2 (Docker or podman).
* Python 3.
* Access to an LLM: an Anthropic API key, AWS Bedrock credentials, or an Anthropic-compatible LLM gateway.
* An email address you can read right away. Work or personal addresses are fine. Privacy-relay and disposable addresses are not accepted.
* A few free local ports.

The details, including podman on Apple Silicon, are in [Prerequisites](https://github.com/duplocloud/devkit/blob/main/docs/getting-started/prerequisites.md). On Windows, set up WSL 2 first: [Windows: set up WSL](https://github.com/duplocloud/devkit/blob/main/docs/getting-started/windows-wsl.md).

### On an Apple Silicon Mac

Run the platform natively. In the folder you cloned, set this line in `.env`. If you haven't run the DevKit yet, there's no `.env`: copy `.env.example` to `.env` first.

```
STUDIO_PLATFORM=linux/arm64
```

Run `./run.sh` as usual. The setting is kept when you upgrade.

## Which version to run

Run the [latest DevKit release](https://github.com/duplocloud/devkit/releases/latest). Each release pins matching versions of the platform's images, and the start script keeps your `.env` in step with them, so you don't set image versions yourself.

To install a release, clone it by its tag, shown on the release page:

{% code overflow="wrap" %}
```bash
git clone --branch <release-tag> https://github.com/duplocloud/devkit my-agent
```
{% endcode %}

To move a DevKit you already have to a release, run `./scripts/upgrade_dev_kit.sh --version <release-tag>`, then `./run.sh`. An upgrade never changes an image version you set yourself, with `--studio-tag` or by editing `.env`. If the `_TAG=` lines in your `.env` don't match the release's `.env.example`, delete them from `.env` and run `./run.sh` again. See [Upgrading](https://github.com/duplocloud/devkit/blob/main/docs/upgrading.md).

## What happens on first run

You clone the repository and run its start script. The commands are in [Install and sign in](https://github.com/duplocloud/devkit/blob/main/docs/getting-started/install.md).

1. **You enter an admin email.** This becomes your login for the local portal.
2. **DuploCloud requests a trial license for that email** and sends you a verification link. The run waits for you to click it, then continues on its own. If the wait times out, click the link anyway and run the script again; it picks up the same request.
3. **You set a password and choose your LLM provider.** The script then starts the platform and creates a workspace for you to build in.
4. **You sign in** to the portal at `http://localhost:4210`.
5. **You land on Get your first agent.** Until you install an agent beyond the ones the DevKit sets up for you, the portal opens on this page instead of the ticket list. It offers the same paths as this Quick Start:
   * **Install an agent**: open the Marketplace and install a ready-made agent.
   * **Create your own agent**: run the `/duplo-extension` skill in your coding agent from your DevKit folder, or use Agent Studio if it's enabled.
   * **Run it on your own infrastructure**: links to the Terraform for AWS, Azure and GCP and to the Helm chart. Admins also get **Open Cloud Setup**, which runs the Terraform for you. See [Deploy to Your Cloud](deploy-to-your-cloud.md).

   **Skip for now** hides the page for the rest of this browser tab's session. **Don't show this again** hides it in this browser for good.

### The "Deploy to your own cloud" banner

While you use the local DevKit, a banner under the top header on every page tells you the platform can also run in your own AWS, Azure or GCP account. It opens with **You're on the local devkit.** and links to the installation guide with **Read the docs here**.

- **Admins** see an **Open Cloud Setup** button that opens the Cloud Setup agent. The button appears once the Cloud Setup agent is loaded.
- **Members** see a note that an admin sets it up with the Cloud Setup agent.
- Click **×** to hide the banner for the current browser session. Click **Don't show again** to hide it in this browser.
- The banner doesn't appear on the Get your first agent page or on the Cloud Setup page.

![Add Ticket page in the local DevKit with the Deploy to your own cloud banner and Open Cloud Setup bu](../.gitbook/assets/getting-started-install-the-devkit-add-ticket-page-in-the-local-devkit-with.png)

{% hint style="warning" %}
DuploCloud issues **one license per email address**. The DevKit reuses or recovers the license it already has, so you shouldn't need another. If you already hold a license token, pass it with `--license <jwt>` to skip the trial request.
{% endhint %}

How the DevKit handles licenses is in [Configuration: Licensing](https://github.com/duplocloud/devkit/blob/main/docs/configuration.md#licensing). For how licenses work across DuploCloud, see [License](licensing.md).

## Where the DevKit stores things

Everything stays on your machine, in the folder you cloned:

| What | Where |
| --- | --- |
| Settings, credentials and your license token | The `.env` file |
| Your agents | `extensions/<name>/`. Upgrades and resets never touch this folder. |
| Platform data: database, file store, search index and loaded agents | Container volumes |

Stopping the DevKit keeps your data. Some reset commands delete the volumes but keep your license. [What each command destroys](https://github.com/duplocloud/devkit/blob/main/docs/cli-reference.md#what-each-command-destroys) lists exactly what each one removes.

## Where to go next

**Next step in the Quick Start:** [Add Providers and Validate Access](add-providers-and-validate-access.md).

To connect your accounts and build in the DevKit:

| To do this | Read |
| --- | --- |
| Connect an AWS account and ask the agent about it | [Connect AWS](https://github.com/duplocloud/devkit/blob/main/docs/getting-started/connect-aws.md) |
| Connect Azure, GCP, or another cloud or tool | [Connecting Providers](integrating-providers/README.md) |
| Connect a Kubernetes cluster | [Connect Kubernetes](https://github.com/duplocloud/devkit/blob/main/docs/getting-started/connect-kubernetes.md) |
| Build your first agent | [Build Your Own Agent](build-your-own-agent/README.md), or the DevKit guide [Build your first agent](https://github.com/duplocloud/devkit/blob/main/docs/getting-started/build-your-first-extension.md) |
| Get a working setup fast | [Quickstart](https://github.com/duplocloud/devkit/blob/main/docs/quickstart.md) |
| Upgrade to a newer DevKit | [Upgrading](https://github.com/duplocloud/devkit/blob/main/docs/upgrading.md) |
| Fix a problem | [Troubleshooting](https://github.com/duplocloud/devkit/blob/main/docs/troubleshooting.md) and the [FAQ](https://github.com/duplocloud/devkit/blob/main/docs/faq.md) |
| Look up a command or flag | [CLI reference](https://github.com/duplocloud/devkit/blob/main/docs/cli-reference.md) |

When your team is ready to use your agents, see [Deploy to Your Cloud](deploy-to-your-cloud.md).

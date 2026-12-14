---
description: Move from the DevKit on your laptop to your own DuploCloud portal in your cloud account, so your whole team can use your agents.
---

# Deploy to Your Cloud

The DevKit is for you, on your own machine. When you want your team to use your agents, run the platform in your own cloud account as a **portal**. Each portal is one **environment**: a named deployment with its own license.

{% stepper %}
{% step %}
## Get ready

Connect a provider for the cloud account you'll deploy into, and choose two hostnames on a domain your company owns: one for the portal and one for its web terminal. Decide how DNS and the HTTPS certificate will be handled. See [What you need first](installation/README.md#what-you-need-first) and [DNS and certificate](installation/README.md#dns-and-certificate).
{% endstep %}

{% step %}
## Deploy your portal with Cloud Setup

From the DevKit, activate the Cloud Setup agent and run its wizard. It creates your portal in your cloud account, and you review exactly what it will create before you approve it. The wizard's **License** step gets your portal its environment license automatically, using your DevKit license. See [Deploy Your Portal to Your Cloud](installation/README.md).

To register the environment in the DuploCloud Console yourself instead, see [Create an Environment](create-an-environment.md).
{% endstep %}

{% step %}
## Create your DNS records

Only if your DNS isn't managed by your cloud: create the records Cloud Setup lists at your DNS provider. See [Using a different DNS provider](installation/README.md#using-a-different-dns-provider).
{% endstep %}

{% step %}
## Sign in and add your agents

Open the portal URL Cloud Setup gives you and sign in as the admin you set up in the wizard. A new portal opens on **Get your first agent**: **Open Marketplace** takes you to the Marketplace in AI Admin, and **Create an agent** shows how to start building one with the DevKit, or in Agent Studio if it's enabled.

![Get your first agent on a new portal](../.gitbook/assets/get-started-v100-cloud.png)

Then activate agents from the Marketplace in your new portal, or deploy the agents you built in the DevKit. See [Marketplace Agents](../marketplace-agents/README.md) and [Deploy Your Own Agents](deploy-your-own-agents.md).
{% endstep %}
{% endstepper %}

{% hint style="info" %}
**Prefer Terraform or Helm?** Install the portal yourself:

* AWS: [duplo-ai-aws-terraform](https://github.com/duplocloud/duplo-ai-aws-terraform)
* Azure: [duplo-ai-azure-terraform](https://github.com/duplocloud/duplo-ai-azure-terraform)
* GCP: [duplo-ai-gcp-terraform](https://github.com/duplocloud/duplo-ai-gcp-terraform)
* Any Kubernetes cluster, with the Helm chart: [duplo-ai-helm](https://github.com/duplocloud/duplo-ai-helm)
{% endhint %}

## Get help

Stuck on a step, or not sure which path fits? [Join the DuploCloud community on Slack](https://join.slack.com/t/duplocloudcommunity/shared_invite/zt-4giaauoyc-qWZS7cCJo36iUV18BeesPg) and ask the DuploCloud team and other people running DuploCloud.

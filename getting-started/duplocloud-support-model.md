---
description: >-
  How to contact DuploCloud Support, and what support covers
---

# Getting Help with DuploCloud

How you get help depends on your plan. Starter users get community support; Pro and Enterprise include 24×7 support from DuploCloud's engineers. See [Plans and Support](duplocloud-support-options-standard-vs.-managed-operations.md) for what each plan includes.

## How to Contact DuploCloud for Support

* **Starter:** ask in the [DuploCloud community on Slack](https://join.slack.com/t/duplocloudcommunity/shared_invite/zt-4giaauoyc-qWZS7cCJo36iUV18BeesPg), or email [support@duplocloud.net](mailto:support@duplocloud.net).
* **Pro and Enterprise:** use the shared Slack or Microsoft Teams channel created during onboarding, or email [support@duplocloud.net](mailto:support@duplocloud.net).
* **Problems with the AI's behaviour:** email [ai-reporting@duplocloud.net](mailto:ai-reporting@duplocloud.net). See [Reporting AI Concerns](../reporting-ai-concerns.md).

## What Support Covers

On Pro and Enterprise, support includes help with:

* Setting up, configuring and troubleshooting Marketplace agents and agents you build.
* Debugging agent performance and unexpected AI behaviour, such as hallucinations.
* Connecting providers and designing workspaces, scopes and permission sets.
* Cloud and Kubernetes resources that the platform's agents manage, including Kubernetes upgrades.
* Integrating agents with your CI/CD pipelines.
* Investigating unexpected cloud cost increases.

For hands-on work beyond support, such as migrations, on-call SRE or penetration testing, see [Expert Services](duplocloud-support-options-standard-vs.-managed-operations.md#expert-services).

## Unsupported or Partially Supported Features

Support has some limits. Examples of needs we do not or only partially support include:

* Patching an application inside a Docker image.
* Monitoring alerts in a Network Operations Center (NOC).
* Troubleshooting application code.
* Database configuration.
* Application Functional, Stress and Load testing.

## Getting Help in the Portal

### Ask AI

Ask AI answers questions about DuploCloud from the current product documentation, without leaving the page you're on. Click **Ask AI** in the lower-right corner of any page.

<div align="left"><figure><img src="../.gitbook/assets/getting-help-02-ask-ai-launcher.png" alt="The Ask AI button" width="140"><figcaption></figcaption></figure></div>

Type your question, or pick one of the suggested questions. You can attach a screenshot or a log with the paperclip. Each answer links to the doc pages it used.

<div align="left"><figure><img src="../.gitbook/assets/getting-help-03-ask-ai-home.png" alt="Ask AI with suggested questions and Your questions" width="452"><figcaption><p>Ask AI, as an administrator sees it</p></figcaption></figure></div>

* **Your questions** lists the questions you've asked, so you can search them and pick up where you left off. Administrators can switch to **All users** to read anyone's questions; only the person who asked can continue a question.
* If an answer doesn't solve your problem, click **Didn't help? Create a HelpDesk ticket**. The HelpDesk form opens with your question filled in.

#### Do it for me

When an answer lists steps to follow in the AI Studio pages, it can offer **Do it for me**. Ask AI then carries out the steps on the page you have open: it opens pages, fills in fields and clicks buttons for you, and each step shows in the chat and in a run card on the page.

* You stay in control of changes. Ask AI does not save anything on its own: where a click would save a change, the page waits until you click **Approve**.
* When a step needs a delete confirmation, Ask AI hands over to you and you click **Confirm** yourself.
* Ask AI never reads or types secrets such as passwords or keys. When a field needs one, you type it yourself.
* You can click **Stop** at any time to end the run.
* Each question has one run at a time. While a run is in progress you can't send another message on that question, and a run ends on its own after 30 minutes, if you close or leave the page, or if the run outlasts its answer.
* Ask AI stays on the AI Admin and DevOps pages; it does not follow links that leave the portal.
* On pages with a multi-step wizard, Ask AI works through the wizard one step at a time: it opens a step, fills in that step's fields, clicks its **Next**, and submits once the steps are done. You can see each step as it is filled.
* When the run finishes, Ask AI reports in the chat how it went.

<!-- screenshot-needed: An Ask AI answer with steps showing the Do it for me button, and the run card on the page while a run is in progress -->

Ask AI is on by default. An administrator can turn it off by adding the **Disable Ask AI (Mini Help Desk)** flag in [System Settings](../armor/settings.md). To turn off only **Do it for me** and keep Ask AI answering questions, set the `ai-ask-docs-guided-disabled` setting to true; a run in progress ends when either is switched off. Unset, **Do it for me** is on.

### Creating a ticket from any page

The same panel has a **HelpDesk** tab, so you can hand a task to the agent without leaving the page you're on. **New ticket** takes a message, the LLM model and scopes, with personas, skills, memory and auto-approve under **Advanced**. **Previous tickets** lists your earlier tickets. See [Tickets](../armor/tickets.md).

<div align="left"><figure><img src="../.gitbook/assets/getting-help-04-mini-helpdesk.png" alt="The HelpDesk tab with the New ticket form" width="452"><figcaption></figcaption></figure></div>

On the HelpDesk's own ticket pages and on administration pages, the panel shows Ask AI only.

### The Help menu

Click the **Help** icon (**?**) in the upper-right corner of any page.

<div align="left"><figure><img src="../.gitbook/assets/getting-help-01-help-menu.png" alt="The Help menu" width="225"><figcaption></figcaption></figure></div>

* **What's New?** opens the [Product Updates](../product-updates.md), the release notes for each version.
* **FAQs** opens the [FAQs](../faqs.md).
* **Documentation** opens this documentation.
* **Slack Community** opens an invitation to the DuploCloud community on Slack. It appears on portals you run with the DevKit or deploy to your own cloud.
* **Trust Center** opens DuploCloud's Trust Center, with its security and compliance information.

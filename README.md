---
description: DuploCloud is a platform for building and running AI agents that work on your cloud, Kubernetes, and DevOps tools. Start by installing the DevKit.
cover:
  light: .gitbook/assets/Banner_Image_Light.png
  dark: .gitbook/assets/Banner_Image_Dark.png
coverY: 0
---

# Overview

DuploCloud is a platform for building and running AI agents that work on your infrastructure: AWS, Azure, GCP, Kubernetes, Git, and the DevOps tools around them. You can use ready-made agents from the Agent Marketplace, or build your own.

## How the platform is built

The platform has three broad parts.

1. **ARMOR: multiplayer Claude.** ARMOR runs Claude as a service that a team can share, so several people can work together in one Claude session. It provides what a shared session needs: workspaces, role-based access control (RBAC), providers, credentials, token management and more. For the full write-up, see [The Three-Layer Architecture](introduction/the-three-layer-architecture.md).
2. **Agents, built on ARMOR.** An agent is a complete application for one use case, with its own UI, API and MCP server. Its business logic runs on Claude through ARMOR. Where a step doesn't need AI, an agent also has the option to call APIs and run background threads directly, so it can combine AI workflows with traditional workflows that use no tokens. For how agents work, see [The Agent Framework](introduction/the-extension-framework.md).
3. **Agent Studio and the DevKit, for building agents.** You start by describing what the agent should do in plain English, and the agent is built and deployed for you. **Agent Studio** does this from a page in your portal. The **DevKit** runs the platform on your own machine and works as a Claude Code plugin, so building an agent feels like vibe coding.

These docs explain how to use the platform. They start with a Quick Start that ends in a working agent, then cover the concepts, advanced topics, and best practices for building agents.

## Get started

To get started, install the **DevKit**. It runs the whole platform on your own machine, so you can connect a cloud account and try an agent before anything touches your production environment.

**[Go to the Quick Start →](getting-started/choose-your-path.md)**

## Further reading

For the thinking behind the platform, see the DuploCloud blog:

* [How Is Platform Engineering Evolving with AI — and What Is an Agentic IDP?](https://duplocloud.com/blog/agentic-internal-developer-platform/)
* [The Future of DevOps in an AI-Native Enterprise](https://duplocloud.com/blog/the-future-of-devops-in-an-ai-native-enterprise/)
* [Beyond Personalized Agents: Enterprise DevOps Need Multiplayer AI](https://duplocloud.com/blog/ai-native-devops-platform-requirements/)
* [What is Agentic DevOps? A 2026 Guide](https://duplocloud.com/blog/agentic-devops/)

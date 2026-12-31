---
description: Give Agents read-only search over your own documents by registering a vector database, an embedding model, and Knowledge Base collections.
---

# Knowledge Base

The Knowledge Base gives an Agent access to your own documents. You upload files to a **knowledge base** (a collection), the platform embeds them into a Qdrant vector database, and the Agent searches that knowledge base, read-only, while it works a Ticket.

Agents can then answer from your runbooks, policies, and internal procedures instead of from general knowledge alone.

## How it fits together

| Component | Description |
| --------- | ----------- |
| **Provider** | The registered connection to a Qdrant vector database: its endpoint URL and API key. |
| **Embedding model** | The model that turns documents and questions into vectors. An administrator registers the models that knowledge bases can use. |
| **Knowledge base** | An isolated set of documents in one Qdrant collection, embedded with one model and owned by one Workspace. |
| **Scope** | What you attach to a Ticket. Each knowledge base gets a read-only Scope named `kb-<name>-readonly`. |

The Agent never receives the Provider's API key. When a knowledge base is provisioned, the platform mints a **read-only token for that one collection** and stores it on the knowledge base's Scope. Only that token reaches the Agent, and only for knowledge bases attached to the Ticket.

Administrators manage Providers, embedding models, and knowledge bases under **Administration** → **Knowledge Base**. Workspace users see the knowledge bases their Workspace can search under **AI DevOps** > **KB**.

{% hint style="info" %}
The Knowledge Base menus, and the **Knowledge Base** tab on the **Providers** page, appear only when the global **EnableKnowledgeBaseUI** setting is `true`. If you don't see them, ask your DuploCloud administrator to turn the setting on.
{% endhint %}

## Before you start

Your DuploCloud administrator provisions the Qdrant vector database and gives you its **endpoint URL** and **API key**.

The embedding model runs from the DuploCloud Agent, so the Agent needs access to the model's provider:

* **AWS Bedrock**: the Agent's AWS identity needs `bedrock:InvokeModel` on the model.
* **OpenAI**: the Agent needs an OpenAI API key.
* **Self-hosted**: the Agent needs the URL of your OpenAI-compatible embedding server, such as Ollama, Hugging Face TEI, or vLLM.

If you are unsure which applies to your environment, ask your DuploCloud administrator.

## Registering the vector database

To register Qdrant as a Knowledge Base Provider, complete the following steps:

1. Go to **Administration → Knowledge Base**. The **Providers** tab lists the registered vector databases.
2. Click **Add Provider**.
3. Enter a **Name**, and optionally a **Description**.
4. Leave **Type** set to **Qdrant**.
5. In **Endpoint URL**, enter the endpoint including the port, for example `http://qdrant.example.internal:6333`.
6. Click **Next**.
7. On the **Credentials** step, enter a credential **Name** (letters, numbers, `-` and `_`, no spaces) and the **API Key**.
8. Click **Create**.

<figure><img src="../.gitbook/assets/kb-add-provider.png" alt="The Add Provider form with Type set to Qdrant"><figcaption><p>Registering a Qdrant Provider</p></figcaption></figure>

<figure><img src="../.gitbook/assets/kb-admin-providers.png" alt="The Knowledge Base page in AI Admin listing a registered Qdrant Provider"><figcaption><p>A registered Provider on the Providers tab</p></figcaption></figure>

{% hint style="info" %}
Always include the port in the endpoint URL. The Agent's Qdrant client reads the port directly from this value.
{% endhint %}

## Registering an embedding model

A knowledge base can only use an embedding model an administrator has registered. To register one, complete the following steps:

1. In **Administration** → **Knowledge Base**, select the **Models** tab.
2. Click **Add Model**.
3. Select the **Provider**: **AWS Bedrock**, **OpenAI**, or **Self-hosted (on-prem)**.
4. Select a **Model ID**. Picking a listed model fills in its **Dimension**. You can also type a custom model ID and enter its dimension yourself.
5. Optionally, enter a **Display Name**.
6. Leave **Enabled** on. Turn on **Set as default** to pre-select this model when you create a knowledge base.
7. Click **Create**.

<figure><img src="../.gitbook/assets/kb-add-model.png" alt="The Add Embedding Model form with AWS Bedrock and Cohere Embed v4 selected"><figcaption><p>Registering Cohere Embed v4 on AWS Bedrock</p></figcaption></figure>

When you click **Create**, the platform sends a test request to the model, so registration fails if the Agent cannot reach it. See [Before you start](#before-you-start).

<figure><img src="../.gitbook/assets/kb-models-list.png" alt="The Models tab listing a registered default embedding model"><figcaption><p>The registered model on the Models tab</p></figcaption></figure>

## Creating a knowledge base

To create a knowledge base, complete the following steps:

1. In **Administration** → **Knowledge Base**, on the **Providers** tab, click the Provider's name.
2. Click **Add**.
3. Complete the fields described below.
4. Click **Create**.

<figure><img src="../.gitbook/assets/kb-add-collection.png" alt="The Add Knowledge Base form"><figcaption><p>Creating a knowledge base</p></figcaption></figure>

| Field | Description |
| ----- | ----------- |
| **Name** | Becomes the Qdrant collection name and the Scope name, `kb-<name>-readonly`. |
| **Description** | Optional summary of what the knowledge base holds. |
| **Distance Metric** | Vector similarity metric. Defaults to **Cosine**. |
| **Embedding Model** | One of the registered, enabled models. The default model is pre-selected. **Cannot be changed after creation.** |
| **Owner Workspace** | The Workspace that manages this knowledge base's documents. Workspaces you later share it with get read-only access. |
| **Vector Size** | Taken from the selected embedding model. Not editable. |

The knowledge base starts in a **Pending** state while the platform creates the Qdrant collection and mints its read-only Scope. It becomes **Ready** shortly afterward.

<figure><img src="../.gitbook/assets/kb-collection-pending.png" alt="A Provider's collections, one Pending and one Ready"><figcaption><p>A new knowledge base provisioning in the Pending state</p></figcaption></figure>

{% hint style="info" %}
You cannot change the embedding model after creation, because questions must be embedded with the same model as the documents. To move to a different model, create a new knowledge base.
{% endhint %}

## Sharing with other Workspaces

The owner Workspace can search its knowledge base and add or delete documents. To let another Workspace search it as well, complete the following steps:

1. Open the knowledge base, and select the **Shared Workspaces** tab.
2. Click **Add Workspace**, and select the Workspaces to share with.

<figure><img src="../.gitbook/assets/kb-shared-workspaces.png" alt="The Shared Workspaces tab showing the owner Workspace"><figcaption><p>The Shared Workspaces tab</p></figcaption></figure>

Shared Workspaces get **read-only** access: their Tickets can search the knowledge base, but their users cannot change its documents. Sharing is also how the knowledge base's Scope reaches a Workspace. The Workspace's **Knowledge Base** tab has no **Add Scope** button. See [Workspaces](workspaces.md).

## Uploading documents

To add documents to a knowledge base, complete the following steps:

1. Open the knowledge base, and select the **Documents** tab.
2. Click **Add Document**.
3. Click **Add files** or **Add folder**, and select what to upload.
4. Click **Upload**.

<figure><img src="../.gitbook/assets/kb-upload-dialog.png" alt="The upload dialog with one Markdown file selected"><figcaption><p>Uploading a document</p></figcaption></figure>

Supported file types are PDF, Word (`.docx`), Excel (`.xlsx`, `.xls`), PowerPoint (`.pptx`), HTML, Markdown, plain text, JSON, CSV, YAML, and log files, up to 2 GB each.

Each document is split into chunks, embedded with the knowledge base's model, and written to Qdrant. When ingestion finishes, the document shows a **Ready** status and its point count.

<figure><img src="../.gitbook/assets/kb-document-ready.png" alt="The Documents tab showing an ingested document with Ready status"><figcaption><p>An ingested document showing Ready status</p></figcaption></figure>

Users in the owner Workspace can also upload and delete documents from **AI DevOps** > **KB** without opening AI Admin.

## Finding a Workspace's knowledge bases

In **AI DevOps**, select **KB** to see every knowledge base the current Workspace can search. Use **Owned by this workspace** and **Shared with this workspace** to filter the list.

<figure><img src="../.gitbook/assets/kb-workspace-list.png" alt="The KB page in AI DevOps listing a Ready knowledge base"><figcaption><p>The knowledge bases a Workspace can search</p></figcaption></figure>

## Attaching a knowledge base to a Ticket

Once a knowledge base is Ready, its read-only Scope `kb-<name>-readonly` is available to Tickets in the owner Workspace and in every Workspace it is shared with.

To give an Agent access to a knowledge base, complete the following steps:

1. In **AI DevOps**, open **HelpDesk** and add a Ticket.
2. Click **Select Scopes**.
3. Select the `kb-<name>-readonly` Scope for the knowledge base you want the Agent to search.

<figure><img src="../.gitbook/assets/kb-ticket-scope.png" alt="The Select Scopes menu on a new Ticket with the kb-platform-runbooks-readonly Scope"><figcaption><p>Attaching a knowledge base Scope to a Ticket</p></figcaption></figure>

## Verifying retrieval

Ask the Agent something that can only be answered from an uploaded document. The Agent searches the knowledge base and answers from the passages it retrieves.

The search appears in the Ticket as a `vector_search` tool call, so you can always tell whether an answer came from the Knowledge Base or from the model's general knowledge.

## How access is scoped

* `vector_search` is **read-only**. An Agent cannot write to, modify, or delete a knowledge base.
* The tool is available only when a knowledge base Scope is attached to the Ticket. Tickets without one have no such tool.
* The per-collection token is held only within the tool and never enters the prompt, the system prompt, or logs.
* Tokens expire and are re-minted automatically before they lapse.

## Improving answer quality

Retrieval quality depends on what you upload.

* **Prefer structured documents.** Headings, tables, and short sections retrieve far better than long unbroken prose.
* **Keep one topic per knowledge base.** A focused knowledge base retrieves more precisely than one holding everything.
* **Instruct the Agent in its Persona.** A Persona told to search the Knowledge Base first, cite its source, and say plainly when something is not covered produces noticeably more grounded answers.

## Troubleshooting

| Symptom | Likely cause |
| ------- | ------------ |
| **Add Model** fails on **Create** | The Agent cannot reach the embedding model. Check that the model is enabled for your account and region, and that the Agent has access to the model's provider. See [Before you start](#before-you-start). |
| No models to choose from when creating a knowledge base | No embedding model is registered and enabled. Register one on the **Models** tab. |
| Knowledge base stays in **Pending** | The vector database cannot be reached. Verify the Provider's endpoint URL and port. If those are correct, contact your DuploCloud administrator. |
| Knowledge base reaches **Failed** | Usually an incorrect API key on the Provider. Re-enter the key your administrator provided. |
| A document shows **Failed** | The file type is not supported, or the Agent could not reach the embedding model while ingesting it. |
| Scope missing from the Ticket picker | The knowledge base is not Ready yet, or the Ticket's Workspace neither owns it nor has been shared it. |
| Agent answers without searching | No knowledge base Scope was attached to the Ticket. |
| Agent cannot find something you uploaded | Confirm the document shows **Ready** with a non-zero point count, and that the knowledge base's Scope is attached to the Ticket. |

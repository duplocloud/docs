---
description: Platform-wide System Settings and Global Secrets that admins manage in one place.
---

# Settings

The **Settings** section holds two platform-wide admin stores: **System Settings** (arbitrary, typed configuration values) and **Global Secrets** (arbitrary name/value secrets available platform-wide).

## System Settings

A System Setting is a name/type/value entry — not a fixed list. A small set of known settings (e.g. a LangFuse observability URL) show up as ready-made templates, but admins can also define any custom setting a workspace or the platform needs to read. The list shows each setting's **Name**, **Type**, **Value**, **Description**, **Labels**, and **Last Modified** time.

Go to **Administration → Settings → System Settings**.

![System Settings, empty](../.gitbook/assets/settings-step-01-system-settings-empty.png)

Click **+ Add** and fill in:

* **Type\*** — **String**, **Number**, **Flag** (true/false), or **YAML** (a list or map). Pick the type first: it decides which predefined settings the **Setting** list offers.
* **Setting\*** — **Custom Setting** to define your own, or one of the predefined settings of the chosen type. A predefined setting fills in its own name and description, and drops out of the list once it has been created.
* **Name\*** — required for a custom setting; 2–100 characters, using letters, numbers, `.`, `_`, and `-` only. The name can't be changed after the setting is created.
* **Value\*** — the input control matches the chosen Type: a text field, a number field, a True/False toggle, or a YAML editor
* **Labels** (optional) — free-form tags for grouping related settings; pick an existing label or type a new one and press Enter
* **Description** (optional) — up to 500 characters

Click **Create**. To change or remove a setting later, use the **⋮** menu on its row (**Edit** or **Delete**). The type can't be changed when editing.

![Add System Setting form, empty](../.gitbook/assets/settings-step-02-add-setting-empty.png)

![Add System Setting form, filled in](../.gitbook/assets/settings-step-03-add-setting-filled.png)

![System Setting added](../.gitbook/assets/settings-step-04-setting-added.png)

{% hint style="info" %}
Settings created here are platform-wide (**Global** scope). A separate **Workspace Settings** page, under **Settings → Workspace Settings** in a workspace's sidebar, lets you define a same-named setting scoped to just that workspace — it overrides the global value for that workspace only, the same override pattern used by [LLM Mappings](agents/llm-models.md#llm-mappings) and [Quotas](access-control/quotas.md).
{% endhint %}

### Predefined settings

These appear in the **Setting** dropdown, under their own **Type**, rather than needing a custom name. Anything not listed here can still be added as a **Custom Setting**.

| Setting | Type | Default | What it does |
|---|---|---|---|
| **Hidden Menu Items** | YAML | — | Sidebar menu items to hide. See [Hidden Menu Items](#hidden-menu-items). |
| **Hidden Header Icons** | YAML | all shown | Navbar icons to hide, as a YAML map of icon id to flag. Recognised ids are `faults-notification-non-admin`, `trust-center`, and `help`. |
| **Hide Single Workspace Selector** | Flag | `false` | Hides the Workspace dropdown for users who only have one workspace. |
| **Workspace Memory Default (New Tickets)** | Flag | `true` | The starting state of the **Workspace Memory** toggle on a new ticket. |
| **Collapse Advanced Options (Add Helpdesk Ticket)** | Flag | — | Collapses the Advanced Options section by default when creating a ticket. |
| **Disable Product Analytics** | Flag | — | Stops asking users for analytics consent and collects nothing. Users are asked for consent by default. |
| **Allow kubectl/kubeconfig for static-token Kubernetes scopes** | Flag | off | Enables `kubectl` and **Download kubeconfig** for scopes backed by a static, long-lived credential. Off by default, because those credentials never expire on their own. |
| **LangFuse URL** | String | — | Base URL of the LangFuse instance embedded on the **Observability → LangFuse** page. |

{% hint style="info" %}
**Hidden Menu Items** and **Workspace Memory Default** can be set globally or per workspace; the rest are platform-wide only. A workspace value **replaces** the global one rather than merging with it.

The `-non-admin` suffix on a header icon id is load-bearing: `faults-notification-non-admin` hides that icon from User-role users only, never from administrators.
{% endhint %}

### Hidden Menu Items

The form lists the built-in menu ids, each set to `false`. Set an id to `true` to hide it:

```yaml
ai-suite-projects: true
ai-suite-knowledge-bases: true
```

A plain list of ids works too. For an agent you built, find the menu id in its manifest, under `menus`.

* Hiding a section hides everything under it. A section also disappears once all of its items are hidden.
* A workspace value replaces the global list, so include everything you want hidden in that workspace.
* Only the global setting affects the **Administration** sidebar.
* The change applies on the next page reload.

{% hint style="warning" %}
Hiding a menu item doesn't block access. People can still open the page by its URL. To control access, use [permission sets](access-control/permission-sets.md).
{% endhint %}

### Sign-in settings

These aren't in the **Setting** dropdown. Add them as a **Custom Setting** with the exact name below. They're platform-wide only, and take effect at the next sign-in without a restart.

| Setting | Type | Default | What it does |
|---|---|---|---|
| **google-oauth-relay-enabled** | Flag | — | Sends Google sign-in through DuploCloud's OAuth relay, so your Google OAuth client only needs DuploCloud's redirect URLs. `true` always uses the relay, `false` never does. When unset, the relay is used only with DuploCloud's own Google client. |
| **google-oauth-relay-url** | String | `https://auth.duplocloud.com/oauth/google/callback/` | Replaces the relay address. It doesn't turn the relay on by itself. |

### Allowed sign-in proxies (`sso-proxy` label)

Some tools sit behind a DuploCloud sign-in proxy, so people reach them with their portal session instead of a separate login. Before the portal sends anyone to such a proxy, it checks the proxy's address against an allow list. If the address isn't on it, the page stops with "*address* isn't an allowed sign-in proxy".

To allow a proxy, add a **String** setting with the **`sso-proxy`** label:

* **Name** — any name, for example `grafana-sso`. Only the label matters.
* **Value** — the proxy's address, for example `https://grafana.example.com`. Only the scheme, host and port are compared, so any path is ignored.
* **Labels** — `sso-proxy`

Add one setting per address. A setting in **System Settings** allows the proxy everywhere. A setting in a workspace's **Workspace Settings** allows it only for links opened from that workspace, on top of the system-wide ones.

## Global Secrets

Global Secrets are name/value pairs available platform-wide — distinct from [Provider](providers/README.md) credentials, which are tied to a specific cloud/tool integration. A Global Secret is just a value your agents can reference, merged in alongside any Workspace-, Project-, or Ticket-level secrets.

Go to **Administration → Settings → Global Secrets**.

![Global Secrets, empty](../.gitbook/assets/settings-step-05-global-secrets-empty.png)

Click **+ Add** and fill in:

* **Key\*** — the secret's name; cannot be changed after creation
* **Value\*** — the secret value; hidden by default, with a show/hide toggle

Click **Add**. To replace a secret's value or remove it, use the **⋮** menu on its row (**Edit** or **Delete**). Editing keeps the key and asks for a new value.

![Add Secret form, empty](../.gitbook/assets/settings-step-06-add-secret-empty.png)

![Add Secret form, filled in](../.gitbook/assets/settings-step-07-add-secret-filled.png)

![Secret added, value masked](../.gitbook/assets/settings-step-08-secret-added-masked.png)

{% hint style="info" %}
Once saved, a secret's value is always masked in the list and API responses: it shows as `********` followed by the last 4 characters, or as `********` alone for values shorter than 8 characters. Workspace-level secrets live under **Settings → Workspace Secrets** in a workspace's sidebar. If a Workspace, Project, or Ticket defines a secret with the same key, that more specific value takes precedence over the Global one.
{% endhint %}

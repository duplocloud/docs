---
description: Search the record of who did what across the HelpDesk and AI Studio, and send it to cloud storage for long-term retention.
---

# Audit Trail

The Audit Trail records who did what across the HelpDesk and AI Studio: every change made through the API, failed and denied requests, and live-session activity. Administrators can search it from the admin portal, and operators can also ship the same records to cloud storage for long-term retention.

## Browse the Audit Trail

The Audit Trail is admin-only. You need the Administrator or AI Studio Admin role to open it. Audit records contain user emails, request paths and payloads, so the API refuses the search to anyone else even if they reach the URL.

To open it, in the admin portal go to **Analytics** > **Audit Trail**. You can also open a single workspace's events from the **Audit Trail** tab on that workspace's page under **Workspaces**.

The cards at the top count the matching **Events**, and how many of them **Failed** (4xx and 5xx responses), were **Access Denied** (401 and 403) or were **Server Errors** (5xx).

### Search and filter events

The filters apply as soon as you change them. Each one you've set shows as a chip next to **Applied**; click **×** on a chip to remove that filter, or **Reset** to clear them all.

* **Workspace**: one workspace, **(All Workspaces)** (the default for administrators), or **(No workspace)** for requests that never resolved one.
* **Time Range**: **1 Hour**, **24 Hours** (the default), **7 Days**, **30 Days**, **All Time**, or **Custom** to pick **From** and **To** dates.
* **Search**: matches anywhere in the request path, the action name, or the recorded payload. Case doesn't matter.

Below those are more filters. Click **Fewer filters** to hide them; when they're hidden, **More filters** shows how many of them are set.

* **Actor**: the user who made the request. Pick from the list or type an email.
* **Event Type**: for example API requests, or live-session connections, disconnections and calls.
* **Action**: the API action that handled the request, for example `Personas.Update`.
* **Method**: `GET`, `POST`, `PUT`, `PATCH` or `DELETE`. **Hide reads** hides GET requests but keeps events that aren't API requests.
* **Result**: **Any**, **Success** (2xx), **Failed** (4xx and 5xx), **Denied** (401 and 403), **Server Error** (5xx), or **Custom** to enter a status-code range.

Method and Result apply to API requests only. Live-session and system events have no status code.

![Audit Trail filters, with Hide reads applied](../../.gitbook/assets/audit-trail-v100-step-01-filters.png)

The table shows the time, actor, workspace, operation and result of each event, with the elapsed time in milliseconds, newest first. Sorting by a column works for time ranges of 30 days or less. **Refresh** runs the search again.

### View an event

Click a row to expand it. The details show:

* **Event**: the event ID, the request ID (or connection ID for live-session events), the time and the event type. Each ID has a copy button.
* **Who**: the actor, the signed-in user, any "on behalf of" identity, whether they're an admin, and the workspace.
* The action, the method and URL, and the final status, or for live-session events the hub, method and result.
* **Request Payload**: a masked copy of what the request sent (see [What's captured](#whats-captured)), cut short at 8 KB.

![An expanded audit event](../../.gitbook/assets/audit-trail-v100-step-02-detail.png)

Below the details:

* **View event** opens the whole event.
* **Copy event as JSON** copies it to the clipboard.
* **Filter by this actor** and **Filter by this action** narrow the list to that actor or action.

![The buttons below an expanded event](../../.gitbook/assets/audit-trail-v100-step-03-detail-actions.png)

### Share or export a search

* **Copy link to this search** copies a link that opens the Audit Trail with the same filters.
* **Export CSV · first 200** downloads up to 200 of the events that match, with timestamp, event type, actor, action, method, path and status code. If more events match, narrow the time range or filters and export again.

### When search isn't enabled

The Audit Trail reads from a ClickHouse audit store. If the operator hasn't enabled it (see [Configure audit sinks](#configure-audit-sinks)), the page shows **Audit log search is not enabled for this environment** instead of a table. This is different from a search that matches nothing. Events may still be recorded by the other sinks.

## What's captured

* **Write requests**: every POST, PUT, PATCH and DELETE, with the method, path, query string, status code, elapsed time, the action that handled it, and a masked copy of the request payload. GET requests are not recorded by default; operators can turn them on with `Audit:Http:IncludeGetRequests` (`Audit__Http__IncludeGetRequests=true`), and exempt busy read actions with `Audit:Http:ExcludedActions`. A failed GET is always recorded.
* **Failed requests**: any request that ends with a 4xx or 5xx status, including authentication failures (401, 403) and routing errors (404, 405) that never reach an action. If an action fails partway through, its event is still recorded.
* **Live-session activity**: SignalR hub calls, connections and disconnections, with the hub, method and disconnect reason.
* **Who made it**: the effective user, the signed-in user, the workspace, whether the user is an administrator, and any "on behalf of" identity for requests made by bots or Slack.

Health checks (`/health`, `/healthz`) are not recorded.

**Sensitive fields are masked automatically.** In the recorded payload, any field whose name contains one of the following is replaced with `***`: `secret`, `key`, `password`, `token`, `certificate`, `cert`, `auth`, `bearer`, `accesskey`, `secretkey`, `privatekey`, `passphrase`, `credentials`, `passcode`, `sessionid`, `connectionstring`, `jwt`, `ssh`. Fields marked as secret in the code are masked too, whatever their name.

## Configure audit sinks

This section is for operators who run the HelpDesk service. Audit records go to every enabled sink, configured under the `Audit` section of the service's configuration (or the matching environment variables, such as `Audit__ClickHouse__Enabled`).

A logger-based sink is always on and writes through the service's existing logging configuration. The other sinks are off by default.

| Sink | Settings | Used by the Audit Trail page |
| --- | --- | --- |
| ClickHouse | `Audit:ClickHouse:Enabled`, `ConnectionString`, `TableName` (default `audit_events`), `RetentionDays` (default `90`), `AllowTtlShortening` (default `false`) | Yes, this is the only sink the page searches |
| Amazon S3 | `Audit:S3:Enabled`, `BucketName`, `Prefix` (default `audit/`), `Region` (default `us-east-1`) | No |
| Azure Blob Storage | `Audit:AzureBlob:Enabled`, `ConnectionString`, `ContainerName`, `Prefix` (default `audit/`) | No |
| Google Cloud Storage | `Audit:Gcs:Enabled`, `BucketName`, `Prefix` (default `audit/`) | No |

**ClickHouse.** The service creates the table on first use and keeps rows for `RetentionDays`. Use `Username=` (not `User=`) in the connection string, or ClickHouse falls back to its `default` account. The account needs permission to create and alter the table. Lowering `RetentionDays` on an existing table only takes effect if you also set `AllowTtlShortening` to `true`. When it does, rows older than the new window are deleted permanently.

**Amazon S3.** Records are written in batches as newline-delimited JSON, under date-partitioned keys (`<prefix>year=YYYY/month=MM/day=DD/<event type>/...`), so you can query them with Athena without a repair step. The service's AWS credentials need `s3:PutObject` on the bucket and prefix.

{% hint style="info" %}
This audit trail covers the AI Studio and HelpDesk API. It's separate from the DuploCloud infrastructure audit trail available elsewhere in the platform.
{% endhint %}

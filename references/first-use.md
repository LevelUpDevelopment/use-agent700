# Connect your own Agent700 account

Use this walkthrough when someone asks for setup help or wants a live operation and has no working connection. For advice, examples, installation, documentation or mock tests, skip setup. A question about the steps calls for an explanation only.

For guided setup, use the person's app and plain language. Give one relevant step at a time. Pause when they need to enter something privately. Ask only for a status such as “saved” or a redacted error code. Never ask for a password, token, copied request, screenshot or screen share. Never create, reveal, change or revoke credentials on the user's behalf during the walkthrough.

## 1. Find a private connection first

Check available tools and account context without reading secrets. Ask which client they use only if unclear. If an approved personal connection already works, skip creation. If offered per-user sign-in, use that first. Skip to the check if it connects. A skill or a documentation search alone gives no account access.

Choose just the applicable path below. Confirm where the user can safely save a credential **before** telling them to generate one.

- **Claude or Cowork, individual plan.** On Pro or Max, if the organization permits sending the credential through Claude and ReadMe, open [Connectors](https://claude.ai/customize/connectors) → **Add** → **Add custom connector**. Use a distinct name and the [official Agent700 MCP address](https://agent700.readme.io/docs/mcp) `https://agent700.readme.io/mcp`. Check for **API key** and **Send as → Authorization: Bearer**. If available, leave the private key field empty until step 2. Claude supplies the Bearer prefix. ReadMe forwards that header for API execution. Keep a separate documentation-only connection free of credentials. If the field is unavailable or the connection is shared, use the next path.
- **ChatGPT or shared Claude and Cowork workspaces.** Open the approved Agent700 app or connector in the client's app or connector settings. Choose **Connect** or **Sign in** if available. A working personal sign-in needs no new password. If an approved service asks for an app password on its separate, private account setup page, use that page in step 2. Never use a shared API key field, OAuth client secret or custom instructions. A fixed credential on a team connector can grant its access to every user. A local secret is not automatically available to a hosted assistant.
- **Cursor, Codex or Claude Code.** Prefer your project's existing private backend or approved per-user connector. For an existing OAuth connection, use Cursor's MCP settings, `codex mcp login <server-name>` for the configured server, or Claude Code's `/mcp` panel. For an app-password integration, identify the backend's secret manager and the entry the client code actually reads. A developer can map a private vault entry to `AGENT700_APP_PASSWORD` in that backend process only. This example name works only if your backend reads it. Save through the vault UI, restart the affected service if required and keep the credential out of the editor, shell history, shared settings and repository. See the developer notes below.

**No private place to connect?** Stop before creation. Offer a mock and a short request the user can give their administrator, such as “I need a private Agent700 connection for my account in Cowork that can check my session. Where do I sign in?” Do not send it yourself. Never suggest sending a credential to an administrator.

## 2. Create and save one password privately

1. Have the person sign in to their own Agent700 account, open [App Passwords](https://app.agent700.ai/app-passwords) and select **Create App Password**. If redirected to sign-in, reopen the link afterward. This is separate from their usual sign-in password.
2. Pick a unique name such as “Cowork • invoice pilot • December”. Use one password per person and integration. If offered, choose the minimum permissions and shortest practical expiration. A label like “read only” does not restrict access.
3. Let the person complete creation privately. Stop observing before the token appears. In **App Password Created**, use **Copy token to clipboard** once. Save the value directly in the private field or vault chosen in step 1 and finish connecting. Save only the raw token in the Claude API key field. Avoid copying the cURL example. Clear clipboard history where possible and close the dialog.
4. Check **Expires** and **Status** on the matching row. The actual expiration may be a year away. For a weeklong test, plan to delete it after the test even if the date is later. If the value was lost, delete that entry and create a replacement. Do not try to recover it from logs.

Keep credentials out of chats, prompts, screenshots, URLs, files, tickets, model-visible tool arguments and logs. Handle a pasted or exposed value as compromised. Do not echo or use it. Go to step 4 immediately.

## 3. Check the connection without running a model

Offer this prompt, or carry out the check if already requested and the private connection can do it.

> Check only my Agent700 session. Tell me whether it worked. Hide my email, IDs and tokens. Do not run a model or change anything.

Use only `GET https://api.agent700.ai/api/auth/session` through the approved connection. Credentials must be added privately outside the model. A schema lookup is not a test. Do not call chat, embeddings, an agent, billing or another business operation to verify login.

- **200 with a valid identity** means authentication worked. Compare with the intended account privately where possible. If the expected identity is unknown, report “Authenticated, account match unverified.” A mismatch means stop and reconnect. Do not disclose the returned fields.
- **401** means the credential was not accepted. Check the private binding, expiration and status. An expired session may need renewal without replacing the app password. Never retry a known-lost credential. Avoid repeated attempts. **403** means stop and verify access with the administrator. A missing tool, timeout or blocked network means the session remains unverified.
- **Before organization work**, verify the intended membership and role with `GET /api/organizations/my` when authorized. Stop on conflicting or missing information. A session check alone proves neither organization access nor billing scope.

End a setup-only request here. Resume an original live request only within its authorized scope.

## 4. Remove or replace access

Open [App Passwords](https://app.agent700.ai/app-passwords), match the exact name and expiration, check **Last Used** if needed, then select **Delete** on that row and confirm. Refresh and verify it is absent or inactive. Remove only that old value and its cached access tokens from the connector or vault. Preserve any replacement and confirm it still works. Disconnecting a client alone does not revoke the password. Do not assume previously issued sessions end immediately.

For routine rotation, create a new uniquely named password, switch the private binding, verify the session and then delete the old entry. For suspected exposure, revoke the affected entry first. Follow the organization's incident process.

## Developer notes

An existing valid bearer credential needs only the session GET. Skip app login for that check. The [session endpoint](https://agent700.readme.io/reference/getauthsession) accepts an app password directly as a bearer credential. For a backend using [app login](https://agent700.readme.io/reference/postauthapplogin), send the secret privately as the JSON field `token` to `POST /api/auth/app-login` at `https://api.agent700.ai`. Hold the resulting `accessToken` in memory and respect `expiresIn`. Use it as a bearer credential for the session check. Never send an app password as a model-visible login payload. Do not forward authentication on redirects.

See [Agent700 authentication](https://agent700.readme.io/reference/authentication-4), [Claude connector settings](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp), [ReadMe header forwarding](https://docs.readme.com/main/docs/mcp), [ChatGPT authentication](https://developers.openai.com/plugins/build/auth), [Cursor](https://cursor.com/docs/context/mcp), [Codex](https://developers.openai.com/codex/mcp/) and [Claude Code](https://code.claude.com/docs/en/mcp) for current options.

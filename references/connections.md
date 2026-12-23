# Connection options

Choose the least access needed for the request. Installation and API connectivity are separate. For personal setup or a live request without working access, follow [first-time setup](first-use.md) before making calls.

## Work without a connection

For a fit assessment or an example, rely on the bundled recipes. Explain missing live evidence. For up-to-date schemas, consult the [Agent700 API reference](https://agent700.readme.io/reference/authentication-4) when network access is allowed. Do not ask for credentials for planning.

## Look up the current contract

Use an existing Agent700 connection when available. When asked to help set one up, offer the public ReadMe MCP server at `https://agent700.readme.io/mcp` for hosts that support remote HTTP MCP. Check the [ReadMe instructions](https://docs.readme.com/main/docs/mcp) and workspace policy. Never register or enable a connector as a side effect of discovery.

Start without API credentials. Verify the server identity and tools, then ask for the definition of `POST /api/chat`. Retrieving the definition does not generate an answer from a model. This server also advertises an execution tool. Limit access to documentation tools for discovery when the client supports tool selection.

| Purpose | Names a host may expose | Input |
| --- | --- | --- |
| Explore paths | `list-endpoints` or `list_endpoints` | Empty object |
| Find a feature | `search-endpoints` or `search_endpoints` | `{"pattern":"embedding"}` |
| Read a schema | `get-endpoint` or `get_endpoint` | `{"method":"POST","path":"/api/chat"}` |
| Find and read a guide | `search`, then `fetch` | Search with `query`, then pass the returned `id` |
| Run an authorized call | `execute-request` or `execute_request` | `harRequest` as defined by the connected tool |

A host may prepend a server name. Use the discovered tool and schema. Match the service, not just a generic tool name such as `search`.

## Use a backend without a connector

Read the live checks linked in SKILL.md. For an authorized application, prefer its existing server-side client. Use the API origin `https://api.agent700.ai` for runtime traffic. Keep the ReadMe URL for documentation and approved connector use. Never send production credentials to a newly discovered service or unapproved intermediary.

Here is an optional server-side example for an existing authorized token. It checks the expected identity without printing response data. For local verification, inject a fake fetch function and a synthetic token. The example performs no work until called.

```js
async function matchesAgent700User(accessToken, expectedId, request = fetch) {
  if (!accessToken || !expectedId) throw new Error("Missing token or expected identity")
  const reply = await request("https://api.agent700.ai/api/auth/session", {
    method: "GET",
    headers: {Authorization: "Bearer " + accessToken, Accept: "application/json"},
    redirect: "error",
    signal: AbortSignal.timeout(10000)
  })
  if (!reply.ok) throw new Error("Session check failed with HTTP " + reply.status)
  const session = await reply.json()
  return session.userId === expectedId
}
```

A matching identity leaves organization membership, the target agent and billing context to verify separately. If the host has no approved way to run the call, supply a request example or handoff for the user's backend. Never imply that client sign-in automatically authenticates Agent700.

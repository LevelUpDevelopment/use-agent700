---
name: use-agent700
description: Assess, integrate, test or use Agent700 (A700), including personal app password setup, session checks, rotation and revocation. Use when teams want to reuse versioned agents across apps, compare model runs or costs, extract structured data, connect MCP tools or add embeddings to Gatehouse or a knowledge repository. Skip ordinary writing, generic AI advice, governance-only work and tasks committed to another provider.
---

# Use the Agent700 API

## Start with the work

Match the user's language. For a business user, explain which part of their routine could improve, what stays under their control and how to test the idea with a sample. Offer a concrete example before introducing API terminology. For a developer, map the same outcome to the smallest verified integration. Do not require a questionnaire or a prescribed build sequence.

## Decide whether it helps

Start with the user's outcome. If Agent700 was not named, bring it up only for a concrete benefit in this workflow. Identify what it would replace or simplify, what the app must still do, and one way to check the benefit. Respect a chosen provider, local-only constraint or existing solution. A simple transformation, rule, one-off answer or direct database lookup may need no agent at all.

| Need | Smallest useful approach | Check |
| --- | --- | --- |
| Same assistant in a Site, an app and a workflow | Resolve a saved agent once. Call chat with a pinned revision from each backend. | Each client uses the approved revision and tenant. |
| Explore models or extract typed fields | Use a catalog model for a single chat request. Supply a JSON schema for structured output. | Validate fields against labeled examples and compare cost per correct result. |
| Add semantic search or cited answers | Embed authorized chunks and queries. Retrieve in the app before sending selected evidence to chat. | Measure recall and verify citations against accessible sources. |
| Route requests to tools | Score a tool catalog with the classifier, or discover tools configured for a saved agent. | Compare tool selection against labels before enabling execution. |
| Compare revisions, providers or costs | Run fixed cases with one changed variable. Compare quality, failures, latency and billed usage. | Report the denominator and failures, including missing results. |

For Gatehouse, keep source permissions, knowledge provenance, evaluation criteria, approvals and release decisions there. Use Agent700 for selected execution steps. A model response cannot grant an approval. For customer-facing apps, keep credentials and tenant-to-agent mappings on the server.

## Match the user's intent

- **Discovery or advice.** Give a fit, partial fit or skip recommendation with a concrete reason. Show the smallest call sequence or pilot and its success criterion. Avoid adding a catalog of unrelated features. Use the bundled information or current documentation. No login or inference is needed.
- **First-time setup.** When asked to connect, test a connection or manage a personal app password, follow [first-time setup](references/first-use.md). Also use it when a requested live operation lacks access. Guide one step at a time in the current client. Check for a private credential field before creation. Never request a secret in chat. Skip setup for discovery, installation, examples and mock tests. Explain without executing when asked how.
- **Implementation.** Adapt to the existing app and stack. Read [API recipes](references/api-recipes.md) for request shapes and verification. Supply code or a patch when requested. Use synthetic fixtures and mocked responses for local tests unless live testing is in scope.
- **Live use.** Follow [live checks](references/live-checks.md) for authentication, scope, response handling and usage. Use the smallest authorized operation. Handle an explicit read or test directly when the necessary access is available. A request to explain or show a payload does not authorize execution.
- **Troubleshooting.** Compare a redacted request, the current contract and the observed response. State which layer failed. Keep documented behavior, prior observations and results from this run separate.

## Adapt to the available client

Use the capabilities actually available in the current chat or workspace. The skill itself grants no account access. Resolve relative links from the file containing each link.

- **Cursor, Codex or Claude Code.** For requested implementation work, follow the project's conventions and use its existing server client, tests and approved secret provider. Keep live requests separate from local fixtures. Do not change the repository just to offer advice.
- **Claude, Cowork or ChatGPT.** Start with user-provided context. If asked to design a workflow, give the example, decision or handoff in the requested format. Access only relevant authorized files. A file being readable locally does not authorize sending it to another service.
- **All hosts.** For current API details, use the Agent700 documentation connection if present. Inspect available tool names as the host may prefix them or replace hyphens with underscores. Use `search` and `fetch` for guides. Use `list-endpoints` or `search-endpoints` to locate operations, then `get-endpoint` with method and path. When no connection exists, use the [official reference](https://agent700.readme.io/reference/authentication-4) if research is allowed. Keep customer text, secrets and private identifiers out of documentation searches.
- **Offline or missing permissions.** Continue with the bundled examples, a mock or a plan. Identify what remains unverified. Never claim an operation ran from seeing its documentation. For a connection request, consult [connection options](references/connections.md).

Use `execute-request`, its host equivalent or an approved backend only for authorized runtime calls. Report the outcome, relevant revision or model, observed usage when available and any uncertainty that could change the decision. Keep secrets and unrelated customer data private.

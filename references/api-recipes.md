# Agent700 API recipes

Use origin `https://api.agent700.ai` with the paths below. Include `/api` exactly once. Check the current operation when implementing. Replace placeholders with selected, validated values. Keep all credentials server-side.

## Discover and choose

- Resolve the intended organization using the live checks linked in SKILL.md before a scoped request. For a known agent use `GET /api/agents/{agentId}?revisionId={revisionId}`. Verify the returned agent, organization and revision. The lookup query uses `revisionId`, while chat uses `agentRevisionId`.
- When the agent is unknown, use [list agents](https://agent700.readme.io/reference/getagents) with `GET /api/agents?organization_id={orgId}`. Filter to matching names, IDs and revisions before display. Lists can contain extensive configuration and private prompts. Resolve duplicate names before choosing.
- For model selection use `GET /api/models?organization_id={orgId}&category=text` or choose `embedding` or `classifier`. Use `models[].name`, check active status, required capabilities and pricing. Prefer a pinned agent's model for a reproducible run. A model override changes the experiment.

## Chat and extraction

For [POST /api/chat](https://agent700.readme.io/reference/postchat), use a saved agent when its configuration matters. Replace the illustrative ID and revision with the verified pair.

```json
{
  "agentId": "<verified-agent-id>",
  "agentRevisionId": 7,
  "messages": [{"role":"user","content":"Reply with exactly READY"}],
  "enableMcp": false,
  "mcpAutoApprove": false,
  "streamingEnabled": false
}
```

For a one-off, explicitly selected model, omit both agent fields and supply `model`. This can bill the caller's organization. Never fall back automatically from a missing or denied saved agent to this mode. Check who pays for a shared agent. Verify that overrides actually take effect before relying on them to constrain a tool-enabled agent.

```json
{
  "model": "<catalog-text-model>",
  "messages": [{"role":"user","content":"Extract the order ID from: Order R-42."}],
  "jsonOutputEnabled": true,
  "jsonSchema": {
    "type": "object",
    "properties": {"orderId": {"type": "string"}},
    "required": ["orderId"],
    "additionalProperties": false
  },
  "enableMcp": false,
  "mcpAutoApprove": false
}
```

Parse the returned `response` if it is JSON text. Validate against the schema and check the expected ID. For streaming, set `streamingEnabled` to true and request `text/event-stream`. See live checks for completion handling.

## Retrieval and tool selection

For [POST /api/embeddings](https://agent700.readme.io/reference/post_api-embeddings), send a batch using the selected model name.

```json
{"model":"<catalog-embedding-model>","input":["blue triangle","green square"]}
```

Map `data[].index` back to each input. Check count, finite values and expected dimensions. Use a compatible model and dimensions for query and index. Retain document IDs, versions, access rules and citation locations in the knowledge system. Filter for caller access before retrieval and generation. Reject unsupported references.

For tool routing, discover `GET /api/classifier/models` and inspect `POST /api/classifier` for the current input format. Supply conversation messages and candidate tools with stable IDs and descriptions. Score only allowed candidates. A selection score neither runs a tool nor authorizes it.

For agent tools, prefer `GET /api/agents/{agentId}/mcp/tool-definitions` for discovery and `GET /api/agents/{agentId}/mcp/servers` for configuration. Verify the contract separately for calls and resource reads. Agent-specific MCP examples have disagreed with their schemas about snake_case and camelCase. Do not try both spellings on a live side-effecting call.

## Evaluate revisions

Use a supplied evaluation set or inspect `GET /api/agents/{agentId}/qa-sheets` when authorized. Keep the case set, grader, retrieval snapshot and tool policy stable. Run each case once per variant unless repeats are specified. Report expected calls and budget before a large run. Start with a small authorized sample if limits are uncertain.

Compare by case ID. Record variant, model, revision, expected outcome, observed result, latency, token counts, failures and cost when available. Show paired improvements and regressions. Keep skipped and missing cases visible. Use the application's normal evidence process if requested. Creating QA sheets, posting ratings and changing a revision are separate writes.

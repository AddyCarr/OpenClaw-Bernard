# Meet Retell MCP Server

Source: https://www.retellai.com/blog/retell-mcp-server

---

Retell now supports the Model Context Protocol, or MCP, so you can build and manage voice agents directly from the AI tools you already use. That includes MCP-compatible clients like Cursor, Claude Desktop, Claude Code, Codex-style tools, and more.

With a single MCP connection, your assistant can work directly with the Retell platform to:

- create and update agents
- launch calls
- manage phone numbers
- attach knowledge bases
- run QA

## What Retell MCP Server Can Do

### Agents
- Create agents
- Update agents
- Publish versions
- List agents
- Fetch versions

### Calls
- Start phone and web calls
- Fetch call details
- List calls
- Update call metadata
- Delete calls
- Run QA and reviews

### Phone Numbers
- Import numbers
- Provision numbers
- List numbers
- Fetch number details

### Knowledge Base
- Create knowledge bases
- Attach sources
- Remove sources
- List knowledge bases

### Voices
- List voices
- Clone voices
- Search community voices

### Testing and QA
- Create test cases
- Run tests
- List QA runs
- Rerun QA
- Submit scores

## Setup

- MCP Server URL: https://retell.stlmcp.com
- Auth: Bearer <RETELL_API_KEY>

## Example Prompts

- "List my agents and summarize what each one does."
- "Create a new agent for inbound sales qualification and publish it."
- "Show me the last 20 calls and flag any with low QA scores."

## Best Practices

- Use least privilege — Create API keys with only the permissions you need
- Keep keys out of prompts — Store API keys in client settings
- Prefer read-first workflows — Fetch the current state before updating
- Review destructive actions — Delete and publish should require clear intent
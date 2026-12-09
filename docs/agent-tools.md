# Reviewing a skill or MCP tool

Use this checklist when a change affects tool discovery, arguments, results, permissions or skill selection. The author supplies one working example and one nearby failure. The second maintainer runs both in a fresh, disposable workspace.

## Agree on the boundary

| Review question | Evidence to include in the pull request |
| --- | --- |
| What can the tool read or change? | Name the smallest allowed resource set and test an out-of-scope request against a fake backend. Verify that the backend received zero calls on denial. |
| Who authorizes the operation? | Identify the server-side check for identity, scope and target. Treat tool annotations as hints. Require explicit authorization for writes and verify the denial path even if the client asks to proceed. |
| What can come back? | Document the output schema, error categories and size limit. Test a successful result, an invalid result and an error containing a synthetic private marker. The marker must stay out of responses and logs. |
| Will existing clients still work? | Replay the last supported client's request against the proposed server and validate the result with the old client's decoder. Check the reverse combination if you support rolling upgrades. |

For example, a ticket lookup can accept a bounded identifier and return a state. A request to update that ticket needs a separately authorized operation. A ticket description is untrusted content even when the lookup succeeded. The [MCP tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) covers discovery, schemas, error handling and trust in annotations.

## Try the contract offline

Save this block as `check_contract.py` and run `python3 -I check_contract.py` with Python 3.9 or later and [jsonschema](https://python-jsonschema.readthedocs.io/en/stable/validate/) 4.18 or later installed. It exercises two closed schemas, with no service, network or model calls.

```python
from jsonschema import Draft202012Validator


def closed(fields):
    schema = {"type": "object", "properties": fields, "required": list(fields),
              "additionalProperties": False}
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


request = closed({"ticket": {"type": "integer", "minimum": 1, "maximum": 999999}})
response = closed({"state": {"enum": ["open", "closed"]}})
cases = [
    (request, {"ticket": 1}, True),
    (request, {"ticket": 999999}, True),
    (request, {}, False),
    (request, {"ticket": True}, False),
    (request, {"ticket": 0}, False),
    (request, {"ticket": 1000000}, False),
    (request, {"ticket": 3, "write": True}, False),
    (response, {"state": "open"}, True),
    (response, {"state": "closed"}, True),
    (response, {"state": "deleted"}, False),
    (response, {"state": "open", "diagnostic": "private-marker"}, False),
]
for index, (rule, value, expected) in enumerate(cases, 1):
    if rule.is_valid(value) != expected:
        raise SystemExit(f"contract case {index} failed")
print(f"{len(cases)} contract cases passed")
```

Change the input maximum to 999998 to see case 2 fail. The checks exercise schema behavior only. Substitute the server's actual discovered schemas in your integration suite. With a closed result schema, even an extra optional result field can break an older decoder.

## Test discovery separately

1. Start a disposable server with fixture data. Record the client and server revisions, transport, negotiated protocol version and enabled capabilities. Follow the [lifecycle for the selected protocol revision](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle).
2. Read every page of `tools/list`. Check that each expected tool appears once. Compare the actual names and schemas against the last supported release. Fail on an omitted tool even when the server exits successfully.
3. Call a permitted lookup, an invalid request and a well-formed request outside the fixture's allowed scope. Check both the returned result and the fake backend's call history. Never attach the raw exchange. Use the [MCP conformance suite](https://github.com/modelcontextprotocol/conformance) for additional protocol scenarios on supported transports.
4. For a skill, pair a request such as “look up ticket 12” with “close ticket 12”. The lookup skill should handle only the first. Record the skill selected by each supported client and the tools actually called. [Anthropic's skill creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) uses closely related positive and negative prompts to test selection.
5. Keep the workflow in a portable skill with relative resource links, following the [Agent Skills specification](https://agentskills.io/specification). If distributing a Codex plugin, verify that its marketplace record resolves to the intended manifest and skill directory, following [OpenAI's plugin examples](https://github.com/openai/plugins). Check a clean installation so a developer's global copy cannot mask missing files.

Record **pass**, **fail** or **untested** for each client and version pair. Document a migration path for incompatible changes. When the only change is editorial, rerun the affected examples and links.

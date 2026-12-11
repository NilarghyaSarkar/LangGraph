# LangGraph Tutorials

Run the local Agent Server from the project directory with `uv run langgraph dev`.
Open the Studio URL printed by the CLI, select a graph, and use the corresponding
JSON input below.

| Graph | Example input |
| --- | --- |
| `1_send_basic` | `{"items":["apple","banana"]}` |
| `2_send_specialist` | `{}` |
| `3_send_variable` | `{"exam_name":"Python Quiz","total_marks":50}` |
| `4_send_chained` | `{"company":"Acme"}` |
| `5_send_command` | `{"query":"How does LangGraph dispatch parallel work?"}` |
| `6_subgraphs` | `{"text":"This is an excellent LangGraph tutorial"}` |
| `7_multiagent` | `{"task":"Write a Python function"}` |
| `8_map_reduce` | `{"topic":"Renewable energy"}` |
| `9_deferred_nodes` | `{"topics":["routing","subgraphs"]}` |
| `10_command_parent` | `{"task":"Critical support ticket"}` |

Graph `7_multiagent` also accepts a task like `{"task":"Research renewable energy"}`
to exercise the web branch. For `10_command_parent`, try `{"task":"Routine support ticket"}`
to see the normal subgraph path.

The ten examples simulate their work locally. The separate `agent` graph uses
OpenAI and requires `OPENAI_API_KEY` in the `.env` loaded by `langgraph.json`.

Source: [sourangshupal/langraph-tutorials](https://github.com/sourangshupal/langraph-tutorials/tree/620ae6c98f9a8c25ca653b54bc1f805f559f3a49/app).

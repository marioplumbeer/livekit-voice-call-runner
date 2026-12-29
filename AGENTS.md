# AGENTS.md

## Layout

- `cli/`: parses arguments and starts a run.
- `factory.py`: builds objects and wires them together.
- `config/`, `model.py`: settings and data.
- `core/call_agent.py`: what the agent is (instructions, tools).
- `core/call_session_starter.py`: starts and stops the session. Nothing else.
- `core/call_event_listener.py`: reacts to room and session events.
- `inbound/`, `outbound/`: what differs between the two directions.

## Before adding code

1. Check whether LiveKit already ships it (`livekit.agents`, `livekit.agents.beta.tools`,
   the plugins), at the version in `poetry.lock`.
2. Put it in the module that already owns that job. If none does, add a module
   instead of giving a class a second job.
3. Pass dependencies through the constructor. No setters that must be called later.
4. In a tool, get the session or room from `RunContext`; do not store them on the agent.

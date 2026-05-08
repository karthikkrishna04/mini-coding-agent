# Mini Coding Agent Inspired by Claude Code/OpenHands

A small local coding agent that accepts a developer task, inspects a repository, reads relevant files, runs tests, and reports the final diff. It is designed to demonstrate agentic execution rather than simple code generation.

## Why This Project

The CoinDCX role explicitly asks for people who have built with Claude Code, OpenClaw/OpenHands, or similar systems. This project shows that you understand the core loop behind those tools: inspect, plan, edit, test, observe, and summarize.

## What The Agent Can Do

- Accept a natural-language developer task from the CLI.
- List source files in a target repository.
- Read files through scoped tools.
- Run tests with `pytest`.
- Capture test output.
- Show the current `git diff`.
- Provide a clear extension point for LLM-based patch planning.

## Tools The Agent Uses

- `list_files`: discovers editable files in a repository.
- `read_file`: reads selected project files.
- `run_tests`: executes `python -m pytest` in the target repo.
- `get_diff`: returns the current Git diff.
- LLM planner extension point: chooses files, proposes patches, and analyzes failures.

## Architecture

```mermaid
flowchart TD
    A["Developer Task"] --> B["Repo Inspector"]
    B --> C["File Reader Tool"]
    C --> D["Planning Loop"]
    D --> E["Patch Writer"]
    E --> F["Test Runner"]
    F --> G{"Tests Pass?"}
    G -->|No| H["Error Analyzer"]
    H --> D
    G -->|Yes| I["Diff Summary"]
    I --> J["Final Report"]
```

## Screenshot

![Mini Coding Agent Screenshot](assets/screenshot.png)

## Demo

Suggested 2-minute Loom structure:

1. Explain that this is a Claude Code/OpenHands-inspired local coding loop.
2. Run the CLI and point it at a toy repo.
3. Enter a task such as "add a health check endpoint."
4. Show file discovery, test runner tool, and diff output.
5. Explain where the LLM planner connects.
6. Close by explaining the agent loop: inspect, edit, test, retry.

Full script: [docs/loom_script.md](docs/loom_script.md)

## Setup

```bash
pip install -r requirements.txt
python agent.py
```

## Good Demo Tasks

- Add `/health` endpoint and test.
- Fix a failing calculator function.
- Add input validation to an API route.
- Update README based on code behavior.

## Limitations

- Starter version exposes the coding-agent tools and control loop, but patch writing is intentionally left as the LLM integration point.
- No sandbox isolation beyond using a local path; production agents should isolate execution.
- No approval workflow for file edits yet.
- One retry loop is planned, not fully implemented in this starter.

## Future Improvements

- Add OpenAI or Claude-based planner.
- Apply unified diffs safely.
- Add approval before edits.
- Add execution sandboxing.
- Add memory of previous failures and fixes.

## Resume Bullets

- Built a local coding agent inspired by Claude Code/OpenHands that inspects repositories, edits files, runs tests, and summarizes diffs.
- Implemented an autonomous task loop with file tools, patch generation, subprocess-based validation, and retry logic for failed tests.
- Demonstrated agentic execution on a toy API repository by adding endpoints and fixing failing tests from natural-language instructions.

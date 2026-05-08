# 2-Minute Loom Script

## 0:00-0:15 - Context

"This is a mini coding agent inspired by Claude Code and OpenHands. I built it to demonstrate the core agent loop behind coding assistants: inspect, plan, edit, test, observe, and summarize."

## 0:15-0:35 - Start The CLI

"The user gives the agent a repository path and a natural-language task, such as adding a health check endpoint or fixing a failing test."

## 0:35-1:00 - Show Repo Inspection

"The agent lists source files through a scoped file discovery tool. This is the first step before choosing what files to inspect or edit."

## 1:00-1:25 - Show Tools

"The current tool layer includes file listing, file reading, pytest execution, and git diff summary. These are the same basic capabilities a coding agent needs to act on a repository."

## 1:25-1:45 - Explain LLM Extension

"The next layer connects an LLM planner to select files, propose patches, run tests, and retry after failures. The design keeps the execution loop explicit and debuggable."

## 1:45-2:00 - Close

"This project shows that I understand agentic coding systems beyond prompting: tool use, execution, validation, feedback, and reporting."


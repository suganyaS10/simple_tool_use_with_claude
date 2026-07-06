# Simple Tool Use with Claude

A minimal example of [tool use (function calling)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) with the Anthropic Claude API. Claude is given a single `calculator` tool and decides on its own whether to call it to answer a prompt.

## What it demonstrates

- Defining a tool with a JSON Schema (`input_schema`)
- Passing tools to `client.messages.create(...)`
- Detecting `stop_reason == "tool_use"` and dispatching to the real Python function
- Letting Claude answer directly (`stop_reason == "end_turn"`) when no tool is needed

## Project structure

| File            | Purpose                                                        |
| --------------- | ------------------------------------------------------------- |
| `calculator.py` | The actual implementation — `do_calculate(operation, a, b)`   |
| `calculate.py`  | Tool schema + `prompt_claude(prompt)` that talks to Claude    |

## Prerequisites

- Python 3.9+
- An Anthropic API key ([console.anthropic.com](https://console.anthropic.com))

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project root with your API key:

```
ANTHROPIC_API_KEY=sk-ant-...
```

> `.env` is git-ignored — never commit your API key.

## Usage

The entry point is `prompt_claude(prompt)`. Call it from the terminal:

```bash
# one-liner
python -c "from calculate import prompt_claude; prompt_claude('Multiply 1984135 by 9343116')"
```

Or interactively:

```bash
python
>>> from calculate import prompt_claude
>>> prompt_claude("What is 6 times 7?")     # uses the calculator tool
>>> prompt_claude("Who wrote Hamlet?")      # answers directly, no tool
```

## How it works

1. `calculate.py` sends the prompt plus the `calculator` tool definition to Claude.
2. If Claude decides the tool is needed, it returns a `tool_use` block with the
   operation and operands it chose.
3. The script runs the real `do_calculate(...)` and prints the result.
4. If no tool is needed, Claude's text response is printed directly.

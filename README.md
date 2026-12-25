# Function Calling Kit

Function-calling toolkit starter for typed tools, argument validation, and safe tool execution.

Almost every useful LLM app now depends on reliable tool calling rather than free-form text only.

## Features

- Named tool registry
- Typed argument stubs
- Execution logs
- Error handling for missing tools

## Project layout

```text
src/
  tools.py       # registry + sample weather tool
requirements.txt
```

## Quick start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python -m src.tools
```

## Pattern

```text
Model proposes tool + args -> validate -> execute -> return result -> model continues
```

## Roadmap

- [ ] JSON Schema validation
- [ ] Async tool execution
- [ ] Permission scopes per tool
- [ ] OpenAI / Anthropic adapter layer

## License

MIT

---
title: What I learned giving an LLM 27 tools
date: 2026-10-20
summary: Notes from building a multi agent CLI on the SPHERE testbed, and why guardrails matter more than prompts.
tags: agents, research, python
---

This summer at USC ISI I worked on a multi agent CLI that turns natural language into cybersecurity experiment deployments. Here are a few things that surprised me.

## Tools beat prompts

Every time an agent failed, the fix was rarely a better prompt. It was usually a better **tool**: tighter inputs, clearer errors, and smaller scope.

```python
def deploy_topology(name: str, nodes: int) -> dict:
    """Deploy a named topology. Fails fast on bad input."""
    if not 1 <= nodes <= 64:
        raise ValueError("nodes must be between 1 and 64")
    return {"status": "queued", "name": name, "nodes": nodes}
```

## Evaluate adversarially

We wrote a 50 prompt safety suite. Read more about the testbed at [sphere-project.net](https://sphere-project.net).

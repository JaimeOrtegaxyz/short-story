---
name: short-story
description: Generate a short story (under 4,000 characters) narrated in first person, built on two intertwined planes — a visible plot and a secret/symbolic story underneath — from a country, a time, people, a narrator's age and something at stake drawn at random by a script. Use when the user asks for a short story, a piece of literary fiction, or invokes /short-story.
allowed-tools: Read, Bash(python3 *)
metadata:
  version: "3.0.0"
---

# Short Story

Generate a short story following the structural and stylistic rules in `PROMPT.md`. Read `PROMPT.md` in full before writing.

## The draw

These were drawn at random for this story. Keep all five exactly as they are, unless the user asked for something different:

!`python3 "${CLAUDE_SKILL_DIR}/draw.py"`

## Output

- One story per invocation: 450 to 600 words, and never more than 4,000 characters including the title.
- First-person narration in a plain, spoken, fluid voice.
- A title, followed by the story body. Nothing else before or after it.

## Language

Default to English. If the user requests Spanish or another language, follow the same structural rules in that language.

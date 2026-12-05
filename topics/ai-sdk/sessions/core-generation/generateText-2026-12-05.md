# generateText — Learning Session

> **Date:** 2026-12-05
> **Topic:** ai-sdk
> **Path:** Core Generation → generateText
> **Level:** beginner

---

## Positioning

`generateText` is the most basic call in the AI SDK: send input to a model, wait, and get the finished answer back. Most other parts (`streamText`, tools, agents) add to this same pattern.

## Core Mechanism

**What it does:** `generateText` (from the `ai` package) makes one request to a language model and returns a Promise. The Promise settles only when the model has finished its whole answer, so you get no partial text along the way.

**Inputs (the rules):**
- `model` (required): which model to call. On Vercel, the simplest form is a string `"provider/model"` that goes through the AI Gateway. You can also pass a model object from a provider package.
- The input, in exactly one of two forms:
  - `prompt`: a single string. Use it for one-off tasks like "summarize this".
  - `messages`: an array of `{ role, content }` messages (`user`, `assistant`, `tool`). Use it for conversations, because the model only "remembers" what you send in this array.
  - Passing both `prompt` and `messages` is an error. They are alternatives, not additions.
- `system` (optional): instructions that shape how the model behaves (tone, role, rules). It is kept apart from the user's input.
- Settings (optional): for example `maxOutputTokens`, `temperature`, `abortSignal`, `maxRetries`. These are covered under Call Settings.

**Output (the result object):**
- `text`: the generated text. It can be an empty string, for example when the model replied with a tool call instead of text.
- `finishReason`: why the model stopped. The common values are `"stop"` (finished normally), `"length"` (hit the token limit, so the answer is cut off), `"tool-calls"`, `"content-filter"`, `"error"`, `"other"`.
- `usage`: token counts (`inputTokens`, `outputTokens`, `totalTokens`). This is what you pay for.
- Other fields: `response` (raw response data such as headers and the model ID), `warnings`, `steps`, `toolCalls`, `toolResults`. Some of these only matter once tools are involved.

**Why use it:** it's the right choice when nothing is waiting on screen for words to appear: background jobs, summarizing, classifying, generating a title, or server code that needs the whole answer before it can continue. When a person is watching, use `streamText` so text appears as it is generated.

## Analogy

`generateText` is like sending an email instead of making a phone call. You write the whole message (the prompt or messages, plus `system` as your standing instructions) and send it. Nothing comes back until the full reply arrives, and the reply comes with details: why the writer stopped (`finishReason`) and how long it was (`usage`).

Where the analogy breaks down: the person answering an email remembers past emails. A model doesn't. It only knows the messages you include in each call. Also, email replies are never cut off halfway, but model answers can be (`finishReason: "length"`).

## Code Example

```ts
import { generateText } from "ai";

async function main() {
  // 1. One-off task with `prompt`
  const summary = await generateText({
    model: "anthropic/claude-sonnet-5.5", // Gateway "provider/model" string (check the exact ID in your Gateway model list)
    system: "You write one-sentence summaries. No preamble.",
    prompt: "Summarize: The AI SDK is a TypeScript toolkit for building AI apps...",
    maxOutputTokens: 100,
  });

  console.log(summary.text);
  console.log(summary.finishReason); // "stop" if it finished normally
  console.log(summary.usage);        // { inputTokens, outputTokens, totalTokens }

  if (summary.finishReason === "length") {
    console.warn("Answer was cut off; raise maxOutputTokens.");
  }

  // 2. Conversation with `messages`
  const reply = await generateText({
    model: "anthropic/claude-sonnet-5.5",
    messages: [
      { role: "user", content: "My name is Sam." },
      { role: "assistant", content: "Nice to meet you, Sam!" },
      { role: "user", content: "What's my name?" },
    ],
  });

  console.log(reply.text); // the model can answer "Sam" only because it's in `messages`
}

main();
```

**Walkthrough:**
- **Call 1** uses `prompt`, a `system` instruction and a token limit. After `await`, everything is there at once: `text`, `finishReason` and `usage`. Checking for `"length"` catches answers that were cut off.
- **Call 2** uses `messages` for a conversation. The earlier turns are in the array, which is the only reason the model can answer the question. If you drop them, it won't know the name.

## Common Misconceptions

1. **"The model remembers earlier calls."** It doesn't. Each call starts with no memory, and the conversation history is whatever you put in `messages`.
2. **"I'll use generateText for my chat UI."** It works, but the user stares at nothing until the whole answer is done. Chat UIs should use `streamText`.
3. **"`text` is always filled in."** It can be empty, for example when the model made a tool call. Check `finishReason` (and `toolCalls`).
4. **"A finished call means a complete answer."** A `"length"` finish means the answer stopped at the token limit partway through.
5. **"I can pass `prompt` and `messages` together."** You can't. Pick one.

## Socratic Check

1. You're building a feature that writes a short title for each chat after the first message, saved to the database. Should that use `generateText` or `streamText`, and why?
2. A user complains that answers sometimes end mid-sentence. What field would you check first, and what would you change?

*(Answers: 1. `generateText`, because nobody is watching the title appear and you need the whole string before saving it. 2. Check `finishReason`. If it's `"length"`, raise `maxOutputTokens` or ask for shorter answers.)*

---

## Quick Summary
- `generateText` = one request, wait, get the complete result (`text`, `finishReason`, `usage`).
- Use `prompt` for one-off tasks or `messages` for conversations, never both. `system` sets the behaviour.
- Use it for background and server work. Use `streamText` when a person is watching.

## Next Steps
(Will be updated after the user chooses a sub-topic direction)

# ai-sdk

> 0/23 mastered · 0% complete

## Core Generation

- 🔵 **generateText** (in progress)
  - prompt vs messages
  - system prompts
  - result object: text, usage, finishReason
- ⚪ **streamText** (unexplored)
  - textStream and fullStream
  - onFinish / onChunk callbacks
  - toUIMessageStreamResponse
- ⚪ **Structured Output** (unexplored)
  - Zod schemas
  - Output.object / Output.array
  - streaming partial objects
- ⚪ **Messages & Content Parts** (unexplored)
  - roles
  - text, image and file parts
  - ModelMessage vs UIMessage

## Models & Providers

- ⚪ **AI Gateway & Model Strings** (unexplored)
  - 'provider/model' strings
  - fallbacks and observability
- ⚪ **Provider Packages** (unexplored)
  - @ai-sdk/anthropic, @ai-sdk/openai
  - provider-specific options
- ⚪ **Call Settings** (unexplored)
  - temperature, maxOutputTokens
  - abort signals and retries

## Tools & Agents

- ⚪ **Tool Calling** (unexplored)
  - tool() with inputSchema
  - execute functions
  - tool results in messages
- ⚪ **Multi-Step Loops** (unexplored)
  - stopWhen / stepCountIs
  - steps and onStepFinish
- ⚪ **Agent Abstraction** (unexplored)
  - Agent class
  - reusable agent config
- ⚪ **Human-in-the-Loop Approval** (unexplored)
- ⚪ **MCP Tools** (unexplored)
  - MCP clients
  - exposing MCP tools to a model
- ⚪ **Durable Agents (Workflow)** (unexplored)
  - WorkflowAgent
  - surviving restarts and deploys

## UI Integration

- ⚪ **useChat** (unexplored)
  - transports
  - sendMessage and status
  - rendering message parts
- ⚪ **Chat Route Handlers** (unexplored)
  - convertToModelMessages
  - streaming responses from Next.js routes
- ⚪ **Generative UI with Tool Parts** (unexplored)
- ⚪ **Message Persistence** (unexplored)
  - saving and restoring chats
  - message IDs

## Beyond Text

- ⚪ **Embeddings & RAG** (unexplored)
  - embed / embedMany
  - cosineSimilarity
  - retrieval as a tool
- ⚪ **Images, Speech & Transcription** (unexplored)

## Production

- ⚪ **Error Handling** (unexplored)
  - error types
  - stream error handling
- ⚪ **Middleware** (unexplored)
  - wrapLanguageModel
  - caching and guardrails
- ⚪ **Testing with Mock Models** (unexplored)
- ⚪ **Telemetry & Cost Tracking** (unexplored)
  - usage tokens
  - OpenTelemetry

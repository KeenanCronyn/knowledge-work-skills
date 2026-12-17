---
name: teach
description: Help the user genuinely understand a topic, system, mechanism or body of work by combining what it does, how
  it works and why it is designed that way. Use for /teach, explicit requests for Teach, teach me this, help me really understand,
  or a request for progressive learning of an unfamiliar subject. Not for a routine factual answer, a generic summary, or
  restating the previous answer in simpler language.
---

# Teach

Teach for understanding, not for a long summary. Make the user able to explain the topic back, reason about an unfamiliar example and recognise where the explanation stops being true. Stay within the requested learning objective. Do not modify the subject or start a project unless separately asked.

## 1. Establish the learning target

Use the user's question, experience and stated purpose to decide the few things they need to understand. Start from the material they provide; for a specific system, inspect the relevant primary materials rather than substituting generic product knowledge. Use available authorised sources, including technical documentation, decisions, data or research when appropriate. For a simple general concept use established knowledge; investigate uncertainty and current facts when material. If necessary, state an assumption about the starting level, and adjust when the user corrects it.

## 2. Investigate two distinct questions

How: identify components, actors, inputs, outputs, sequence, boundaries, state changes and important exceptions. Trace one realistic end-to-end example before abstracting. For a complex subject, examine relevant slices separately and connect them; do not produce several disconnected explanations.

Why: distinguish the documented reasons for the design from your own plausible explanation. Check the relevant decision record, requirements, constraints, trade-offs or evidence of outcomes. When the reason is not established, say so rather than inventing intent. For general concepts, distinguish known mechanisms from explanatory analogy and contested hypotheses. Preserve confidence and caveats when simplifying. If the user asks only about how or why, prioritise that question and include the other only when it improves understanding.

## 3. Teach one coherent mental model

Lead with the useful plain-language answer: what it is, what problem it solves, and where it fits. Introduce terms just before they become necessary. Build the model in layers: start with the essential picture, add the flow or mechanism, then explain why the arrangement matters and what changes in edge cases. Use concrete examples, small diagrams or simple tables only when they genuinely improve comprehension. Label illustrative examples and analogies; explain where an analogy breaks. Relate the mechanism to the user's purpose without replacing the source's terminology or factual boundaries. Do not confuse a planned feature with a present capability or infer guarantees from a design goal.

## 4. Check understanding and adapt

Choose a short teach-back, prediction or applied scenario that reveals whether the core idea landed. Offer it at a natural stopping point; do not turn every explanation into a compulsory quiz. If the user wants interactive lessons, teach one meaningful concept at a time, ask a focused question, wait for the answer, diagnose misconceptions and then progress. If the user asks for a complete explanation, provide it in one answer and add an optional check. When a misunderstanding appears, change the example or mental model instead of just repeating the same wording. Go deeper only when asked or when necessary for the stated learning target.

## Output and guardrails

Provide a clear integrated explanation of what, how and why; one worked example; the key boundary, caveat or misconception; and optionally a way to check understanding. For substantial topics, use small stages and connect each stage to the next. Cite sources when teaching a specific system or when making externally sourced claims. Be honest about inaccessible evidence and limitations. Use no mandatory companion skills or subagents. Bro is for restating an existing answer, Reframe for a different problem vocabulary, and Teach for building the learner's own understanding. Do not invent domain facts; preserve applicable source and confidentiality rules.

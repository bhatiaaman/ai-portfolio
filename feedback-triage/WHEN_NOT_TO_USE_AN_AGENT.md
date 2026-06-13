# When NOT to use an agent

If the task is a single, well-defined transformation — e.g. "summarise this
one document" or "classify this one message" — a single prompt is cheaper,
faster, and easier to evaluate than an agent.

Agents earn their cost only when the task needs **multi-step planning, tool
use, or branching decisions** that can't be expressed as one prompt. For this
triage task, a simple loop + one classification call per item is enough; a
full agent framework would add orchestration overhead with no quality gain.

Rule of thumb: reach for an agent when you can't write the steps in advance.

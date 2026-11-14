---
agent: agent
description: Fix one failing pytest test
---
Fix ${input:test}.
Only edit ${input:file}.
Run: pytest -q -k ${input:test}
Stop when it passes.
Reply in 3 bullets. No full files.

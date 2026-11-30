# Shop service: Copilot token optimization demo

A small Python pricing service for practicing GitHub Copilot token and context
optimization. The discount cap is deliberately missing from
[`apply_discount`](src/shop/pricing.py), so `test_discount_is_capped` fails until
the demo fix is applied. The remaining tests should pass.

## Setup

1. Install Python 3.12 or later, VS Code, and GitHub Copilot; sign in to Copilot.
   The Copilot CLI is optional for the CLI exercises.
2. Open **this directory** as the VS Code workspace root so that the included
   [Copilot instructions](.github/copilot-instructions.md),
   [implementer agent](.github/agents/implementer.agent.md), and
   [fix-test prompt](.github/prompts/fix-test.prompt.md) can be discovered.
3. In a PowerShell terminal in this directory:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -e ".[dev]"
   python -m pytest
   ```

   On macOS or Linux, activate with `source .venv/bin/activate` instead.
   The initial result should be **9 passed, 1 failed**:
   `test_discount_is_capped`. A successful fix should make all 10 pass.
4. Confirm the two Agent Debug Log settings in
   [`.vscode/settings.json`](.vscode/settings.json) are enabled before starting
   a measured chat; logging is not retroactive. Features, models, commands,
   tool names, and usage displays can vary by version and account.

Use a separate working copy for the exercises. To restore the planted bug
between runs, **only after checking and saving any work you want to keep**, run:

```powershell
git status --short
git restore -- src/shop/pricing.py tests/
```

This discards tracked changes in those paths and restores the current commit;
it restores the bug only if that commit contains the planted baseline. Start a
fresh chat for each measured run.

## Demo walkthrough

Before starting, verify the expected failing test, debug logging, Copilot sign-in,
and model/tool availability. Locate the failing test and documented discount
rule, then predict the result of an 80% discount on a price of 100. For the
broad-tool comparison, configure additional MCP servers if available. Avoid
exposing sensitive data through tools or logs.

### 1. Find token usage

1. In a new VS Code chat, ask:

   ```text
   Explain apply_discount() in #file:src/shop/pricing.py
   ```

2. Inspect the response's usage information, the chat context-window control,
   and Agent Debug Logs/Summary for input, output, and cached tokens. Explore
   the debug view for system instructions and tool definitions. Note which
   parts of the context are present before the question.
3. Ask `Give me one example call` and compare the cached usage on the follow-up.
   Compare model rates in the picker and, where available, monthly usage in
   [GitHub billing](https://github.com/settings/billing).
4. Optional CLI: ask the same question in `copilot`, then run `/context`;
   compare its context breakdown with VS Code's. Different harnesses may have
   different overhead.

### 2. Compare tool sets

Predict the input-token difference before running the same prompt twice, using
the same model and a fresh chat for each run:

```text
Fix test_discount_is_capped in #file:tests/test_pricing.py.
Only edit src/shop/pricing.py. Stop when pytest passes.
```

- **Run A:** enable the broad built-in tool set and configured MCP servers.
- Restore the baseline, then start a new chat.
- **Run B:** enable only the search, edit, and test-running tools available in
  your version.

Review each diff and run `python -m pytest` to check the full suite. Record input
tokens, cached percentage, tool calls, credits, duration, and test result from
the available debug and usage views. Tool schemas add context; actual savings
and cache behavior depend on the session and configuration.

### 3. Explore cache and context

In a new chat, keep the same model and tools for these questions:

```text
What business rules does #file:src/shop/pricing.py enforce?
Which of those rules is NOT actually implemented in the code?
Which test in tests/test_pricing.py catches that missing rule?
```

Inspect cached usage on the follow-ups. Switch models, ask `Summarize the bug
in one sentence`, and compare the next turn. Cache hits are not guaranteed and
depend on availability, session changes, and cache lifetime.

Optionally, in a long Copilot CLI session, run `/context`, then
`/compact focus on discount rules`, then `/context` again to compare context
size, if those commands are available.

### 4. Capstone: naive vs. focused

1. **Naive:** in a long chat with a powerful model and broad tool set, ask
   `Fix the failing tests.` Record the results.
2. Restore the planted baseline and start a fresh chat.
3. **Focused:** use the project instructions, a suitable lower-cost model, and
   a narrow tool set. The included `implementer` agent is designed for an
   approved plan; give it a brief plan to cap the discount and run the tests.
   Alternatively, invoke `/fix-test` and enter `test_discount_is_capped` and
   `src/shop/pricing.py` for its inputs. The prompt runs the targeted test, so
   run `python -m pytest` afterward to verify the whole suite.
4. Review the diff and confirm only the intended file changed. Compare input
   and output tokens, cache percentage, tool calls, credits, duration, and
   correctness. Results are illustrative, not guaranteed savings.

Optional CLI exercise, if supported by your installed version:

```powershell
copilot -p "Fix test_discount_is_capped in tests/test_pricing.py. Only edit src/shop/pricing.py. Stop when pytest passes." --max-ai-credits 30
```

## Troubleshooting

- **No debug logs:** check both workspace settings and start a new chat after
  enabling them.
- **All tests pass at the start:** verify the current commit contains the
  planted bug, then restore the baseline as described above.
- **The agent edits a test:** review the diff, preserve any wanted work, restore
  the baseline, and retry with the file boundary explicit.
- **Low cache usage or missing UI/commands:** session settings, cache lifetime,
  Copilot versions, and account availability can affect the demonstration.

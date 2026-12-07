# Live Demo: Get Better Coding Help with Less Context

## What this demo teaches

Codex works better when you give it a small, clear task, point it at the right files, and tell it how to check the result. That also avoids spending time and subscription usage on broad exploration and repeated explanations.

The project is intentionally small: a Python API calculates a discounted price. One test fails because a discount can make the price negative. The demo is to locate that behavior, ask Codex for a narrow fix, and verify the fix with the test.

## The 3 habits

1. **Name the target:** tell Codex which file or files matter.
2. **Describe the expected behavior:** say what should happen at the edge case.
3. **Give a check:** run a small, relevant test instead of asking “is it fixed?”

This is the practical meaning of “keep tokens in mind”: avoid asking the model to reread or reason about unrelated code. Exact subscription limits and usage meters vary; check the current product UI rather than relying on a fixed quota claim.

## Before presenting

Run these from the `demo-repo/` directory:

```sh
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest tests/test_pricing.py -q
```

The pricing test command should report one failure before the live fix. Run `ruff check src/ tests/` to confirm lint is clean. Keep `prompts.md` open in a private presenter window; it is gitignored.

## A 20-minute core walkthrough

### 0–3 min: Explain the project

Show `src/api/pricing.py` and `tests/test_pricing.py`. Explain that the function applies percentage and flat discounts, and a final price must not be below zero. Avoid touring the entire repository: it is not needed to solve this task.

### 3–6 min: Show the evidence first

Run:

```sh
pytest tests/test_pricing.py -q
```

Point out the failing zero-floor case. The test is a precise description of expected behavior. It gives Codex evidence and a stopping point.

### 6–10 min: Compare prompts

First use Prompt A from `prompts.md`. It is intentionally vague. Let the audience notice the ambiguity: which discount issue, where to look, and what counts as done?

Then start a fresh Codex task or clear the conversation and use Prompt B. It names the implementation and test files, states the required behavior, asks for the smallest change, and specifies the test command.

Starting fresh makes the comparison fair: the second attempt does not inherit the broad exploration from the first. If time is short, skip running Prompt A and ask the audience to identify what is missing.

### 10–15 min: Inspect the change

Ask Codex to explain the small diff. The intended implementation rounds the result and clamps it to zero. Confirm it did not rewrite unrelated code. Run:

```sh
pytest tests/test_pricing.py -q
```

The same command now passes. Optionally run `ruff check src/ tests/` to demonstrate a second, deterministic check.

### 15–20 min: Recap

Ask: “What did we give Codex that saved effort?” Expected answers: relevant paths, clear expected behavior, an executable test, and a fresh focused context.

## Optional 10-minute PR review MCP segment

Use this segment instead of an optional extension when you want to show how a skill and MCP work together. This local server reviews the current checkout; it does not connect to GitHub or create comments.

### Setup before the session

From `demo-repo/`, install the project dependencies, then register the local MCP server with Codex:

```sh
pip install -e '.[dev]'
codex mcp add local-pr-review -- python "$(pwd)/mcp_server.py"
codex mcp list
```

Restart Codex after adding the server if it is already open. The server has read-only tools and no GitHub credentials. It exposes the tracked diff from `HEAD`, changed file names, and the contents of changed files only. Untracked files are omitted. Keep the demo checkout's change set small so the diff remains focused.

### What to show

1. Explain the distinction: the **MCP server provides data tools**; the **`pr-audit` skill provides review steps**.
2. Ask Codex to run `$pr-audit` on the current changes.
3. Show that the skill asks for the diff, reviews specific risk categories, and produces findings without editing.
4. Point out the context boundary: the server supplies changed code, and the skill asks for changed-file context only when needed. It does not hand over the entire repository.
5. Discuss the tradeoff: these few tools are useful for this workflow, but registering MCP adds setup and makes tool descriptions available to the agent. A local `git diff` command is simpler if MCP does not add value for the team.

The exact MCP setup varies across Codex surfaces. The commands above target the Codex CLI; confirm `codex mcp list` shows the server before presenting.

## Optional extensions

Use these only if the audience is already comfortable with the core workflow:

- **Repository instructions:** show `AGENTS.md` as a short, persistent note for commands and project rules. Keep it concise; it is not a substitute for a clear task.
- **On-demand procedure:** show `.agents/skills/pr-audit/SKILL.md` as a reusable audit checklist. Explain that skill support and invocation syntax depend on the agent environment.
- **Code review:** inspect `src/api/orders.py`. It intentionally has a query in a loop and a debug `print()`. Ask for findings only, and have Codex cite lines without editing. Optionally use the local PR review MCP described above.
- **Tool setup:** `.codex/config.toml` documents the local MCP registration command. Explain that extra tools help only when the task needs them; tool descriptions and outputs also take context.
- **Quota UI:** if available in the product version used that day, show its usage or limits screen. Avoid presenting limits or cost ratios as universal facts because they change by plan and product.

## Presenter cheat sheet

The audience should leave remembering:

- Small task beats “understand everything.”
- Relevant files beat broad repo dumps.
- A failing test makes the problem concrete.
- Ask for a minimal diff and inspect it.
- Run the test; don’t rely on “looks good.”
- Start a fresh task when old context no longer helps.

## Reset and backup

After the demo repository is initialized and the baseline is committed, tag it:

```sh
git tag demo-start
```

To restore the starting point in this disposable demo checkout:

```sh
git reset --hard demo-start && git clean -fd
```

This removes uncommitted work and untracked files. Keep a short screen recording ready as a backup, and use large, high-contrast terminal text.

## Cue cards

See the gitignored `prompts.md` for the two comparison prompts and optional review prompt.

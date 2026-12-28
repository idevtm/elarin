# Editing Elarin

Read README.md and CONTRIBUTING.md first. Keep the handoff and archive intact.
Edit vocabulary and examples in data/, rule descriptions in docs/grammar.md
and owner decisions in docs/decisions.md. Keep examples synchronized.
Preserve existing IDs. Never infer word glosses from passage translations.
Require an owner decision for acceptance. Run python3 tools/check.py before reporting results.

## Browser testing

Use the built-in browser tools or request permission to run Playwright outside the Codex sandbox. Never launch Chrome or Playwright inside the sandbox. Never retry a failed browser launch under the same sandbox restrictions. Pass this instruction to every delegated tester.

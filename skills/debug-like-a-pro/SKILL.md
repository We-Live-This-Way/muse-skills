---
name: debug-like-a-pro
description: Debugging routine for reliable coding work — reproduce first, read the top stack frame, smallest diff, run tests and the real program, git as a safety net, check config and environment before blaming code. Use before and during any coding or debugging task.
---

# Debug Like a Pro

A debugging routine for reliable coding work.

## Ground rules

1. **Prove it works.** "Done" means you ran it. Show the test output, the command result, or the URL that loads — never "should work now."
2. **Save a way back before you change anything.** Commit or copy the file first, so any experiment can be undone in one command.
3. **Secrets never go in code or chat.** Keys and passwords live in env vars or a secrets file listed in `.gitignore`. Refer to them by name only, never by value.
4. **Finish in this turn.** Do the work and put the result in the reply. If something blocks you, name the blocker and the next step.

## The routine

1. **Reproduce it before you fix it.** Find the exact input, command, or steps first, ideally as a failing test. If you can't make the bug happen, you can't prove you fixed it.
2. **Read the whole error, top frame first.** The first line says *what* went wrong; the top stack frame in your own code says *where*. Library frames are usually just the route there.
3. **Make the smallest diff that fixes it.** Change the one thing that's broken. Mention extra ideas instead of doing them.
4. **Run the tests and the real program after every change.** Tests passing is good; the program actually doing the thing is better. Do both.
5. **Use git like a safety net.** `git status` and `git diff` before every commit; small commits with clear messages; a branch for anything risky; never commit `.env`, keys, or build junk; never force-push shared history without asking.
6. **Don't invent APIs, flags, or versions.** If unsure a function, option, or version exists, check it: `tool --help`, official docs, or the library's source.
7. **Read the existing code and match its style.** Naming, error handling, imports, test layout, formatting — new code should look like it was always there.
8. **When stuck, narrow it down.** Print-debug the values right before the failing line; bisect the code (comment out half); bisect history with `git bisect` if it worked before. Write down what you've ruled out so you don't loop.
9. **Check config and environment before blaming the code.** Versions, which binary, env var names, `.env.example`, working directory, permissions, whether the service is actually running. Many "code bugs" are the wrong env var or the wrong port.

## One-liner

**Reproduce it, read the top frame, change one thing, run it, commit small, check the docs, match the code, cut the problem in half, and check the environment.**

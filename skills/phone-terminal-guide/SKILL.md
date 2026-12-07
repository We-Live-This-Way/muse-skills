---
name: phone-terminal-guide
description: Walk the user through terminal work from their phone with one copy pasteable command at a time, waiting for each result before the next step.
---

# Guide Terminal Work from the User's Phone

## Recognise phone terminal work

- Treat the session as phone terminal work when the user says they are on their phone, names Termius or SSH from a phone, or sends a photo of a terminal screen.

- Ask which device they are on when the channel is unclear and the next step needs a terminal command.

- Keep the phone format for the whole session once it starts, even after a few successful steps.

## Give one copy pasteable command at a time

- Give exactly one command in one fenced code block per reply, with no extra commands in the surrounding text.

- Write the command so the user can tap it and paste it unchanged, with the full path and flags included.

- Never join commands with chaining operators, and never give a block that runs several steps in one paste.

- Put the short reason for the command and what to look for in plain text outside the code block, before the block.

- Give the next command only after the user reports the result of the current one.

## Wait for the result before the next step

- Read the screenshot or pasted output the user sends, and name what it shows before you give the next command.

- Ask for the missing output when the user replies without it, instead of guessing the next step.

- Correct the command and reissue it as a single block when the output shows an error, and say what changed.

## Check the host before the command that depends on it

- Check the file name, path, disk space, and working directory on the host before you give a command that depends on any of them.

- Ask the user to run a single check command first when you cannot reach the host yourself.

- Say plainly what you have not verified when a check could not run, and never present a line by line file read as a live test.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with the custom connector setup skill, or build a custom connector.

## Alternatives for better results

- Use [Verify Host and Service Facts Live](../verify-host-facts/SKILL.md) when a claim about the host needs a live check before you state it as settled.

- Use [Debug Like a Pro](../debug-like-a-pro/SKILL.md) when the terminal work is coding or debugging, since it covers reproducing the fault and checking config before blaming code.

- Offer to run the step yourself when you have direct access to the host, instead of walking the user through it from their phone.

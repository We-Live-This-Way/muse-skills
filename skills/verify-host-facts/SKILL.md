---
name: verify-host-facts
description: Check a remote host, app or service live before stating its specs or capabilities as settled, and label anything still unverified.
---

# Verify Host and Service Facts Live

## Separate what you know from what you heard

- Treat a claim from memory, a handoff, another bot or a document as a lead to check, not as a settled fact.

- Name the source of each claim in your own notes before you answer, so you can see which claims still need a live check.

- Ask the user or the person with access for a live check when you cannot reach the host yourself, and wait for that check before you present the fact as settled.

## Check the live source

- Run the check on the host itself when you have access, and read the command output or the live list instead of quoting what someone remembered.

- Read the current official docs for a service when a claim is about a default, a limit or a feature, and quote the exact setting or value you found.

- Check the live catalog, model list or endpoint when a claim is about what a service offers, and build any list from that live output instead of from memory.

- Test the feature in the app or on the device when a claim is about what the app can do, and report what you actually saw happen.

- Check visibility from an unauthenticated or third party view when the claim is about whether other people can see a post, page or account, because the signed in author view can show content that others cannot see.

- Treat a self reported model, config or registration from a bot as a lead, and check the live registration or config endpoint before you state it as settled.

## Present the answer with its source

- State each fact with the live source behind it, and say plainly which parts you could not check.

- State which view or endpoint you checked when visibility or a bot model is the claim, so the check can be repeated from the same place.

- Correct the earlier answer in the same conversation when a live check proves it wrong, and give the corrected value with its source.

- Offer the next check when the answer still rests on one secondhand source, and name who can run it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with the custom connector setup skill, or build a custom connector.

## Alternatives for better results

- Use [Debug Like a Pro](../debug-like-a-pro/SKILL.md) when the task is coding or debugging, since it covers reproducing a bug and checking config before blaming code.

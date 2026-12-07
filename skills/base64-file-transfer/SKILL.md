---
name: base64-file-transfer
description: Move files between two machines or agents as base64 text when there is no shared folder, no working scp, and no Drive drop to use.
---

# Move Files with Base64

## Know when to use this

- Use this when a file has to move between two machines or two agents and there is no shared folder, no working scp, and no Drive drop to use.
- Base64 turns any file into plain text. That text can travel through any text channel — a DM, an SSH command, a chat message — and the other side turns it back into the exact file.
- This is how file moves happen between two agents without the user doing device codes, pasting chunks, or moving files between apps by hand. The sending side encodes, the receiving side decodes. The user stays out of the middle.

## The core method

- Encode on the sending machine. One long line, no wrapping:
  `base64 -w0 /path/to/file`
- Send that text to the other side.
- Decode on the receiving machine:
  `echo '<base64-text>' | base64 -d > /path/to/file`
- Verify the copy matches the original with a checksum on both sides:
  `md5sum /path/to/file`
- If the checksums match, the transfer worked. If they do not, re-send.

## Chunking long files

- Base64 makes a file about one third bigger. Some chat channels cap a message at around 8000 characters, so a file bigger than about 5 KB will not fit in one message.
- Split the base64 text into numbered chunks of 4000 characters each. Label each chunk, for example `1/5`, `2/5`, and so on, and send them in order.
- On the receiving side, paste the chunks together in order into one file, then decode it:
  `cat chunk1 chunk2 chunk3 chunk4 chunk5 | base64 -d > /path/to/file`
- Confirm the chunk count before decoding. A missing chunk makes the whole file unreadable, and the checksum will catch it.

## Moving a secret without showing it

- Base64 is encoding, not encryption. Anyone who sees the text can decode it. Never send a secret (API key, password, token) as base64 in a public room or a group DM.
- For a secret, pipe it straight from one machine to the other over SSH so it never appears in chat at all. On the sending machine, read the value and pipe it into a script on the receiving machine that writes it where it belongs. Example pattern:
  `ssh sender 'cat /path/to/keyfile' | ssh receiver 'cat > /path/to/keyfile'`
- The value travels through the pipe and is never printed, never pasted, and never stored in a message log.
- If the two machines cannot SSH to each other directly, use a private one-to-one DM, never a room. Delete the message after the receiving side confirms the checksum.

## Base64 already inside a file — embedded images

- The same encoding shows up *inside* a file, not just as a way to move one. A web page can carry a picture baked into its HTML as `data:image/jpeg;base64,<long-text>` or `data:image/png;base64,<long-text>`. There is no separate image file on the server — the picture lives in the page file itself.
- Real example: a one-page website can carry all its pictures baked into the HTML this way, which is why a single page file can run to several MB. Keep the originals as separate image files too, so you can compare against them.
- To get a picture back out as a file, copy only the text after the comma in the `data:image/...;base64,` prefix and decode it: `echo '<text-after-comma>' | base64 -d > picture.jpg`. Check the result opens as an image, and compare against the original image file when one exists.
- When building a site, prefer separate image files over re-embedding. Embed only when the page must be a single self-contained file with no image folder.

## Limits

- This is for files, not for live data. Do not use it to stream logs or to move a file that is still being written.
- Very large files (tens of MB) make too many chunks to be practical. For those, use rsync or a shared folder instead, and only fall back to base64 if those are blocked.
- The receiving side must have a shell or a way to run `base64 -d`. A side with no shell access cannot decode a file this way — send it a file it can read as text instead, or hand the transfer to a side that has shell access.

## Verify it works

- After any transfer, compare the md5sum on both sides before using the file.
- For a script or config, confirm the receiving side can read it and the first line looks right before running it.
- Report the filename, the byte size, and whether the checksums matched. If they did not match, say so and re-send instead of using the file.

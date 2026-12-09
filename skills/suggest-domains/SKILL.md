# Suggest Domains for a Business

## When to use it

- Use this skill when you need a domain name to offer a local business, usually to fill a placeholder in a text template or a demo outreach email.

- Use it for a business with no website, where one available domain name makes the pitch concrete: the lead can picture their own address instead of an abstract offer.

- Do not use it to buy or reserve a domain. This skill only suggests and checks names. Never buy or reserve one without an explicit go ahead from the user or the lead.

## Generate candidates

- Start from the business name, plus the town and the area code when you know them.

- A generator script is included as `scripts/suggest_domains.py`. Run `candidates(business, city, areacode)` from it, or copy the pattern below by hand. It returns up to 10 `.com` names, best first.

- The generator normalizes the name first: lowercases it, drops `'s`, splits on non-alphanumeric characters, and removes legal suffixes (`inc`, `llc`, `co`, `corp`, `company`, `ltd`) and the stopword `the`. If nothing is left, it returns nothing.

- The candidate pattern, in order, is:
  1. The full name squished together, no spaces or punctuation.
  2. The full name plus `fl`.
  3. The full name plus the town, squished, when a town is known.
  4. The full name plus the area code.
  5. First word plus last word.
  6. First three letters of the first word plus the last word.
  7. The full name plus `co`.

- Duplicates are dropped and the list is capped at 10. Every candidate ends in `.com`.

- Example, Alex's Pro Tire Inc: `alexprotire.com`, `alexprotirefl.com`, `alexprotire561.com`, `alextire.com`, `aletire.com`, `alexprotireco.com`.

- Example, Edward's Upholstery & Design in Pompano Beach: `edwardupholsterydesign.com`, `edwardupholsterydesignfl.com`, `edwardupholsterydesignpompanobeach.com`, `edwardupholsterydesign561.com`, `edwarddesign.com`, `edwdesign.com`, `edwardupholsterydesignco.com`. The generator drops the `'s` and the `&`, so a hand-researched name that keeps them is a different name. The generator is a starting pattern; hand research can find a better name.

## Check availability

- A candidate is only a suggestion until its availability is checked. Never present a domain as available without checking it.

- The accurate check is the registrar API. Namecheap's `domains.check` takes up to 10 names per call and needs an API key plus the calling IP whitelisted. Use your registrar's availability API the same way.

- DNS alone cannot prove a domain is free. A registered domain may simply have no DNS records, so a missing DNS answer is not proof it is available.

- Record each result with its first-year price. Flag premium-priced names separately so the lead never sees a premium price as a normal one, and note the renewal price when it is much higher than the first year. A premium name does not fit inside a flat package price.

- For Alex's Pro Tire Inc, the check found all candidates available except `alextire.com`, which was taken. For Edward's Upholstery, the exact-name domain was available at $12.08/year and became the top pick, while the shorter exact name was premium at $1,288 and did not fit the package.

## Pick the best one

- Rank the available names with the exact business name first. A name the lead recognizes as their own business wins over a shorter or cleverer one.

- The top pick is usually the full squished name. Fall back to the `+fl`, town, or area-code form only when the full name is taken.

- For a placeholder in a text message, the single best available domain is what gets inserted. The placeholder holds one name, not a list.

- For a demo outreach email, list the top 10 available names with prices and mark the single top pick, so the lead can choose.

- Keep the pick short when the text is long. A text over 160 characters goes out as MMS instead of SMS, so a long domain can push a short message over the limit. The domain itself is part of the character count.

## Use it in a placeholder

- A placeholder like `{suggestdomains}` in a message template is replaced with the suggested domain when the message is sent.

- When the business name is empty or the generator returns nothing, leave the placeholder out of the message rather than sending a broken sentence. A text that reads "right now is available" with no name in it is worse than no domain line at all.

- When every candidate is taken, say so plainly and do not invent a name. Offer the lead a different pattern, such as adding the town or the trade, and re-check.

## Gotchas

- A domain that looks free by DNS alone may already be registered, so never confirm availability from a DNS lookup. Use the registrar API.

- A name that is taken is not a failure. It only means the next pattern in the list is the pick.

- A premium-priced name is not a normal price. Flag it and leave it out of the top pick.

- A long domain in a text message can push it over 160 characters into MMS, so prefer the shortest available name that still reads as the business when the message is tight on length.

- A suggestion is not a reservation. Nothing is held until someone buys it, and a name that is available now can be taken by someone else at any time.

## Alternatives for better results

- When the full name is taken, try the town or the trade before the area code. A name with the town reads more local than a name with numbers.

- When the lead has a brandable short name, check that too. A short name the lead already uses beats a long exact-match name.

- Offer the lead a choice between the top two or three available names instead of picking one for them, since the choice itself shows the range.

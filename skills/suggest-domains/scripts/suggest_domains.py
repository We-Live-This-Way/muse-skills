"""Domain-name suggestions for a lead's business name.

Used by the #SMS sender (and the gallery-demo flow) to fill the
{suggestdomains} placeholder: given a business name, build ~10 candidate
.com domains in the same pattern as the hand-researched Edward's list
(full name, +fl, +city, +area code, short forms), then keep only the
ones that are actually available.

Availability checking is deliberately separate: DNS alone cannot prove
a domain is free (a registered domain may simply have no DNS records),
and this VM's resolver returns synthetic answers for everything, so
DNS checks must run on Maushaus (real DNS) or, better, through the
Namecheap API (domains.check, up to 10 per call). The accurate route is
Namecheap API: needs an API key from Court's Namecheap account plus the
Maushaus IP whitelisted. Until that is set up, treat DNS "free" results
as likely-available, not proven.
"""

import re

LEGAL_SUFFIXES = {"inc", "llc", "co", "corp", "company", "ltd"}
STOPWORDS = {"the"}


def candidates(business, city="", areacode="561"):
    """Candidate .com domains for a business name, best first."""
    b = business.lower()
    b = re.sub(r"'s\b", "", b)
    words = [w for w in re.findall(r"[a-z0-9]+", b)
             if w not in LEGAL_SUFFIXES and w not in STOPWORDS]
    if not words:
        return []
    base = "".join(words)
    first, last = words[0], words[-1]
    city_slug = re.sub(r"[^a-z0-9]", "", city.lower()) if city else ""

    out = []

    def add(x):
        if x and x not in out:
            out.append(x)

    add(base)
    add(base + "fl")
    if city_slug:
        add(base + city_slug)
    add(base + areacode)
    add(first + last)
    add(first[:3] + last)
    add(base + "co")
    return [c + ".com" for c in out[:10]]


if __name__ == "__main__":
    for biz, city in [("Alex's Pro Tire Inc", ""),
                      ("Edward's Upholstery & Design", "Pompano Beach")]:
        print("==", biz)
        for d in candidates(biz, city):
            print(" ", d)

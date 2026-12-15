#!/usr/bin/env python3
"""Check that every in-repo anchor link under aigw/ points at a heading that exists.

`mint broken-links` resolves pages and stops there. It does not look at the fragment, so a
link to a section that was renamed or deleted stays green forever. Phase 2's UK rebrand
renamed headings without updating the links into them -- `#guardrail-behavior-on-the-gateway`
has been dead since then and nothing noticed. The spelling sweep on 2026-09-18 renamed five
more headings, which is what prompted writing this.

    python3 aigw/scripts/check_anchors.py            # report, exit 1 on anything unlisted
    python3 aigw/scripts/check_anchors.py --all      # include the KNOWN baseline in output

ON SLUGS: this does not reimplement Mintlify's slugifier, because getting it wrong invents
failures. Headings and link fragments are compared with every non-alphanumeric character
removed, so `can-t-connect` and `cant-connect`, or `reasoning--thinking` and
`reasoning-thinking`, are treated as the same anchor. Punctuation disagreements are where a
hand-rolled slugifier and a real one part company; word disagreements are where documentation
actually breaks. Only the second kind is reported. The cost is that a genuine
punctuation-only break would be missed, which is the right trade -- it is invisible to a
reader anyway, since the browser scrolls to nothing either way and they see the top of a page
that does contain their section.
"""

import re
import sys
import pathlib
import collections

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO = ROOT.parent

# Anchors that are broken and are not ours to fix in passing. Each needs a destination
# decision, not a correction -- the section it wanted is gone rather than renamed. A
# shrinking baseline: an entry that stops matching anything fails the check, same as the
# endpoint check, so these cannot quietly rot once someone resolves them.
KNOWN = {}


def key(s):
    """Compare on letters and digits only -- see ON SLUGS above."""
    return re.sub(r"[^a-z0-9]", "", s.lower())


def slug(heading):
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    h = re.sub(r"[`*_]", "", h).strip()
    h = re.sub(r"[^a-z0-9\s-]", "", h.lower()).strip()
    return re.sub(r"-+", "-", h.replace(" ", "-"))


SNIPPET_IMPORT = re.compile(
    r"""^import\s+(\w+)\s+from\s+["'](/snippets/[^"']+)["']"""
)


def headings(path, seen=None):
    if seen is None:
        seen = set()
    if path in seen or not path.exists():
        return set()
    seen.add(path)
    out, fence, imports, rendered_lines = set(), False, {}, []
    for line in path.read_text().splitlines():
        if line.strip().startswith(("```", "~~~")):
            fence = not fence
            continue
        if fence:
            continue
        im = SNIPPET_IMPORT.match(line.strip())
        if im:
            imports[im.group(1)] = REPO / im.group(2).lstrip("/")
            continue
        rendered_lines.append(line)
        m = re.match(r"^(#{1,6})\s+(.*)", line)
        if m:
            out.add(slug(m.group(2)))
    rendered = "\n".join(rendered_lines)
    for comp, snippet_path in imports.items():
        if re.search(rf"<{comp}\b", rendered):
            out |= headings(snippet_path, seen)
    return out


def main():
    show_all = "--all" in sys.argv
    pages = {}
    for p in sorted(ROOT.rglob("*.mdx")):
        if "_project" in p.parts:
            continue
        pages["/" + str(p.relative_to(REPO).with_suffix(""))] = headings(p)

    broken, listed = [], collections.Counter()
    link = re.compile(r"\]\((/[^)#\s]*)?#([A-Za-z0-9][A-Za-z0-9_-]*)\)")
    for p in sorted(ROOT.rglob("*.mdx")):
        if "_project" in p.parts:
            continue
        here = "/" + str(p.relative_to(REPO).with_suffix(""))
        for i, line in enumerate(p.read_text().splitlines(), 1):
            for m in link.finditer(line):
                target, anchor = m.group(1) or here, m.group(2)
                if target not in pages:
                    continue  # page-level; mint broken-links already owns this
                if key(anchor) in {key(h) for h in pages[target]}:
                    continue
                if anchor in KNOWN:
                    listed[anchor] += 1
                    if not show_all:
                        continue
                broken.append((f"{p.relative_to(REPO)}:{i}", f"{target}#{anchor}",
                               KNOWN.get(anchor)))

    real = [b for b in broken if b[2] is None]
    print(f"{sum(len(v) for v in pages.values())} headings across {len(pages)} pages")
    print(f"{sum(listed.values())} broken anchors carried as KNOWN "
          f"({len(listed)} distinct)")

    stale = set(KNOWN) - set(listed)
    if real:
        print(f"\n{len(real)} anchor link(s) point at a heading that does not exist:\n")
        for where, what, _ in real:
            print(f"  {where}\n      {what}")
        print("\nEither the heading was renamed -- fix the link -- or the section is gone,\n"
              "in which case it needs a destination and belongs in KNOWN with a reason.")
    if stale:
        print("\nKNOWN entries that matched nothing. The section came back or the link is\n"
              "gone -- delete the entry either way:")
        for a in sorted(stale):
            print(f"  {a}")
    if show_all and listed:
        print("\nKNOWN, for reference:")
        for a, n in listed.most_common():
            print(f"  {n:3d}  {a} -- {KNOWN[a]}")
    if not real and not stale:
        print("\nEvery anchor link under aigw/ resolves to a real heading.")
    return 1 if (real or stale) else 0


if __name__ == "__main__":
    sys.exit(main())

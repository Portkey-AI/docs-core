#!/usr/bin/env python3
"""OCR and denylist gate for documentation screenshots.

Enforces the clean-tenant-only screenshot policy (see aigw/scripts/screenshot-policy.md).
Runs Tesseract OCR over documentation images and fails if any non-quarantined image
matches a denylist rule in aigw/scripts/screenshot_denylist.json (customer names,
credentials, IPs, personal emails, cloud tenant IDs, or employee names/handles).

Existing failing images are recorded in aigw/scripts/screenshot_quarantine.json with
their SHA-256 hash and reason so they are tracked deterministically while preventing
any new or modified leaky screenshot from merging.

Usage:
    python3 aigw/scripts/check_screenshots.py                  # scan all docs images
    python3 aigw/scripts/check_screenshots.py path/to/img.png  # scan specific image(s)
    python3 aigw/scripts/check_screenshots.py --all            # also print quarantined hits
    python3 aigw/scripts/check_screenshots.py --write-quarantine  # regenerate quarantine file
    python3 aigw/scripts/check_screenshots.py --json           # machine-readable report
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from typing import Iterable

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
DEFAULT_DENYLIST = SCRIPT_DIR / "screenshot_denylist.json"
DEFAULT_QUARANTINE = SCRIPT_DIR / "screenshot_quarantine.json"

RASTER_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif"}
SKIP_DIRS = {
    ".git",
    ".github",
    ".agents",
    ".claude",
    ".cursor",
    "node_modules",
    ".watson-shots",
    "__pycache__",
}


@dataclass(frozen=True)
class Rule:
    id: str
    category: str
    label: str
    regex: re.Pattern[str]
    excludes: tuple[re.Pattern[str], ...] = ()


@dataclass
class Match:
    rule_id: str
    category: str
    label: str
    snippet: str


@dataclass
class ScanResult:
    path: str
    sha256: str
    matches: list[Match] = field(default_factory=list)
    error: str | None = None


def load_denylist(path: pathlib.Path = DEFAULT_DENYLIST) -> list[Rule]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    rules: list[Rule] = []
    for category, entries in raw.items():
        if category.startswith("$") or not isinstance(entries, list):
            continue
        for entry in entries:
            flags = 0 if entry.get("case_sensitive") else re.IGNORECASE
            regex = re.compile(entry["pattern"], flags)
            excludes = tuple(
                re.compile(pat, re.IGNORECASE)
                for pat in entry.get("exclude_patterns", [])
            )
            rules.append(
                Rule(
                    id=entry["id"],
                    category=category,
                    label=entry.get("label", entry["id"]),
                    regex=regex,
                    excludes=excludes,
                )
            )
    return rules


def load_quarantine(path: pathlib.Path = DEFAULT_QUARANTINE) -> dict[str, dict]:
    if not path.exists():
        return {}
    raw = json.loads(path.read_text(encoding="utf-8"))
    return raw.get("entries", {})


def file_sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def discover_images(repo_root: pathlib.Path = REPO_ROOT) -> list[pathlib.Path]:
    found: list[pathlib.Path] = []
    for root, dirs, files in os.walk(repo_root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if pathlib.Path(name).suffix.lower() in RASTER_EXTS:
                found.append(pathlib.Path(root) / name)
    return found


def run_tesseract(image_path: pathlib.Path, timeout: int = 30) -> tuple[str, str | None]:
    """Run tesseract on a single raster image file."""
    env = {**os.environ, "OMP_THREAD_LIMIT": "1"}
    try:
        proc = subprocess.run(
            ["tesseract", str(image_path), "stdout", "--psm", "11", "-l", "eng"],
            capture_output=True,
            text=True,
            env=env,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return "", f"tesseract timed out after {timeout}s"
    if proc.returncode != 0:
        err = (proc.stderr or "").strip().splitlines()
        return "", (err[-1] if err else f"tesseract exited {proc.returncode}")
    return proc.stdout, None


def extract_text(image_path: pathlib.Path, max_gif_frames: int = 8) -> tuple[str, str | None]:
    """Extract OCR text from a static image or sampled frames of a GIF."""
    ext = image_path.suffix.lower()
    if ext == ".gif":
        return _extract_gif_text(image_path, max_gif_frames=max_gif_frames)

    text, err = run_tesseract(image_path)
    if err is None:
        return text, None

    # Fallback for formats Tesseract's Leptonica build cannot decode directly (e.g. some AVIF/WebP).
    if shutil.which("ffmpeg"):
        with tempfile.TemporaryDirectory() as td:
            out_png = pathlib.Path(td) / "frame.png"
            conv = subprocess.run(
                ["ffmpeg", "-v", "error", "-i", str(image_path), "-frames:v", "1", str(out_png)],
                capture_output=True,
                text=True,
            )
            if conv.returncode == 0 and out_png.exists():
                return run_tesseract(out_png)
    return "", err


def _extract_gif_text(gif_path: pathlib.Path, max_gif_frames: int = 5) -> tuple[str, str | None]:
    if not shutil.which("ffmpeg"):
        return "", "ffmpeg required to OCR animated GIFs"
    with tempfile.TemporaryDirectory() as td:
        out_pattern = str(pathlib.Path(td) / "frame_%02d.png")
        # Sample evenly at ~0.5 fps (up to max_gif_frames) and upscale 2x for small UI text.
        try:
            conv = subprocess.run(
                [
                    "ffmpeg",
                    "-v",
                    "error",
                    "-i",
                    str(gif_path),
                    "-vf",
                    "fps=0.5,scale=iw*2:ih*2:flags=lanczos",
                    "-frames:v",
                    str(max_gif_frames),
                    out_pattern,
                ],
                capture_output=True,
                text=True,
                timeout=30,
            )
        except subprocess.TimeoutExpired:
            return "", "ffmpeg timed out after 30s"
        frames = sorted(pathlib.Path(td).glob("frame_*.png"))
        if not frames:
            # Very short GIF (< 2s): grab first frame directly.
            first = pathlib.Path(td) / "frame_01.png"
            try:
                conv2 = subprocess.run(
                    [
                        "ffmpeg",
                        "-v",
                        "error",
                        "-i",
                        str(gif_path),
                        "-vf",
                        "scale=iw*2:ih*2:flags=lanczos",
                        "-frames:v",
                        "1",
                        str(first),
                    ],
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
            except subprocess.TimeoutExpired:
                return "", "ffmpeg timed out after 30s"
            if conv2.returncode == 0 and first.exists():
                frames = [first]
            else:
                return "", (conv.stderr or conv2.stderr or "ffmpeg failed on GIF").strip()

        chunks: list[str] = []
        for fr in frames:
            txt, err = run_tesseract(fr)
            if txt:
                chunks.append(txt)
        return "\n".join(chunks), None


def match_rules(text: str, rules: Iterable[Rule]) -> list[Match]:
    """Match OCR text against denylist rules, returning at most one match per rule."""
    hits: list[Match] = []
    for rule in rules:
        for m in rule.regex.finditer(text):
            token = m.group(0)
            if any(ex.search(token) for ex in rule.excludes):
                continue
            start = max(0, m.start() - 25)
            end = min(len(text), m.end() + 25)
            snippet = " ".join(text[start:end].split())
            hits.append(
                Match(
                    rule_id=rule.id,
                    category=rule.category,
                    label=rule.label,
                    snippet=snippet,
                )
            )
            break
    return hits


def scan_image(
    image_path: pathlib.Path,
    rules: list[Rule],
    repo_root: pathlib.Path = REPO_ROOT,
) -> ScanResult:
    try:
        rel = str(image_path.resolve().relative_to(repo_root.resolve())).replace(os.sep, "/")
    except ValueError:
        rel = str(image_path)
    sha = file_sha256(image_path)
    text, err = extract_text(image_path)
    if err:
        return ScanResult(path=rel, sha256=sha, error=err)
    return ScanResult(path=rel, sha256=sha, matches=match_rules(text, rules))


def find_image_references(repo_root: pathlib.Path = REPO_ROOT) -> dict[str, list[str]]:
    """Map repo-relative image path -> list of markdown/mdx files referencing it."""
    refs: dict[str, list[str]] = {}
    img_pat = re.compile(r"""(?:src=["']|!\[[^\]]*\]\()/?([^"')\s#?]+\.(?:png|jpg|jpeg|gif|webp|avif))""", re.IGNORECASE)
    for root, dirs, files in os.walk(repo_root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if not name.endswith((".mdx", ".md")):
                continue
            p = pathlib.Path(root) / name
            rel_doc = str(p.relative_to(repo_root)).replace(os.sep, "/")
            try:
                content = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for m in img_pat.finditer(content):
                img_rel = m.group(1).lstrip("/")
                refs.setdefault(img_rel, []).append(rel_doc)
    for k in refs:
        refs[k] = sorted(set(refs[k]))
    return refs


def check_dependencies() -> None:
    if not shutil.which("tesseract"):
        print("ERROR: `tesseract` binary not found in PATH.", file=sys.stderr)
        sys.exit(2)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="OCR + denylist gate for docs screenshots.")
    parser.add_argument("paths", nargs="*", help="Specific image path(s) to scan (defaults to all docs images).")
    parser.add_argument("--denylist", type=pathlib.Path, default=DEFAULT_DENYLIST)
    parser.add_argument("--quarantine", type=pathlib.Path, default=DEFAULT_QUARANTINE)
    parser.add_argument("--all", action="store_true", help="Print quarantined images in addition to new failures.")
    parser.add_argument("--strict", action="store_true", help="Ignore quarantine and fail on every match.")
    parser.add_argument("--workers", type=int, default=min(8, os.cpu_count() or 4))
    parser.add_argument("--json", dest="as_json", action="store_true", help="Output JSON report.")
    parser.add_argument(
        "--check-aigw-refs",
        action="store_true",
        help="Also fail if any aigw/ page references a quarantined image.",
    )
    parser.add_argument(
        "--skip-verified-quarantine",
        action="store_true",
        help="Skip OCR for quarantined images whose SHA-256 still matches screenshot_quarantine.json (fast CI mode).",
    )
    parser.add_argument(
        "--write-quarantine",
        action="store_true",
        help="Write/refresh screenshot_quarantine.json from current scan findings (preserves manual entries).",
    )
    args = parser.parse_args(argv)

    check_dependencies()
    rules = load_denylist(args.denylist)
    quarantine = {} if args.strict else load_quarantine(args.quarantine)

    if args.paths:
        targets = []
        for raw in args.paths:
            p = pathlib.Path(raw)
            if not p.is_absolute():
                p = REPO_ROOT / p
            if p.is_file() and p.suffix.lower() in RASTER_EXTS:
                targets.append(p)
        targets = sorted(set(targets))
        full_scan = False
    else:
        targets = discover_images(REPO_ROOT)
        full_scan = True

    if not targets and not args.write_quarantine:
        print("Scanned 0 image(s): nothing to check.")
        return 0

    to_scan: list[pathlib.Path] = []
    skipped_quarantined: list[ScanResult] = []
    if args.skip_verified_quarantine and not args.strict and not args.write_quarantine:
        for p in targets:
            try:
                rel = str(p.resolve().relative_to(REPO_ROOT.resolve())).replace(os.sep, "/")
            except ValueError:
                rel = str(p)
            q = quarantine.get(rel)
            if q is not None and q.get("sha256") and file_sha256(p) == q["sha256"]:
                skipped_quarantined.append(ScanResult(path=rel, sha256=q["sha256"]))
            else:
                to_scan.append(p)
    else:
        to_scan = targets

    results: list[ScanResult] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futs = [pool.submit(scan_image, p, rules, REPO_ROOT) for p in to_scan]
        for fut in concurrent.futures.as_completed(futs):
            results.append(fut.result())
    results.sort(key=lambda r: r.path)

    if args.write_quarantine:
        refs = find_image_references(REPO_ROOT)
        existing = load_quarantine(args.quarantine)
        entries: dict[str, dict] = {}
        # Keep manual-only entries (visual audit hits OCR cannot read, e.g. tiny/blurred/logo-only)
        # if the file still exists with the same hash.
        for path_key, meta in existing.items():
            full_path = REPO_ROOT / path_key
            if meta.get("source") == "manual" and full_path.exists():
                entries[path_key] = {
                    **meta,
                    "sha256": file_sha256(full_path),
                    "referenced_by": refs.get(path_key, []),
                }
        for res in results:
            if not res.matches:
                continue
            prev = entries.get(res.path, {})
            entries[res.path] = {
                "sha256": res.sha256,
                "source": "ocr+manual" if prev.get("source") == "manual" else "ocr",
                "rules": sorted({m.rule_id for m in res.matches} | set(prev.get("rules", []))),
                "categories": sorted({m.category for m in res.matches} | set(prev.get("categories", []))),
                "evidence": [f"{m.rule_id}: {m.snippet}" for m in res.matches],
                "reason": prev.get("reason") or "; ".join(sorted({m.label for m in res.matches})),
                "referenced_by": refs.get(res.path, []),
            }
        payload = {
            "$comment": "Quarantined legacy screenshots failing the clean-tenant policy (DOCS-92). Do not add new entries; re-capture in a clean synthetic tenant instead.",
            "policy": "aigw/scripts/screenshot-policy.md",
            "count": len(entries),
            "entries": dict(sorted(entries.items())),
        }
        args.quarantine.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {len(entries)} quarantined entries to {args.quarantine.relative_to(REPO_ROOT)}")
        return 0

    new_failures: list[ScanResult] = []
    quarantined_hits: list[ScanResult] = list(skipped_quarantined)
    hash_mismatches: list[tuple[ScanResult, str]] = []
    errors: list[ScanResult] = []

    scanned_paths = {r.path for r in results} | {r.path for r in skipped_quarantined}
    for res in results:
        if res.error:
            errors.append(res)
            continue
        if not res.matches:
            continue
        q = quarantine.get(res.path)
        if q is not None:
            expected_sha = q.get("sha256")
            if expected_sha and expected_sha != res.sha256:
                hash_mismatches.append((res, expected_sha))
            else:
                quarantined_hits.append(res)
        else:
            new_failures.append(res)

    stale_quarantine: list[str] = []
    if full_scan and not args.strict:
        ocr_hit_paths = {r.path for r in results if r.matches} | {r.path for r in skipped_quarantined}
        for q_path, meta in sorted(quarantine.items()):
            full_p = REPO_ROOT / q_path
            if not full_p.exists():
                stale_quarantine.append(f"{q_path} (file removed)")
            elif meta.get("source") == "ocr" and q_path in scanned_paths and q_path not in ocr_hit_paths:
                stale_quarantine.append(f"{q_path} (no longer matches denylist — remove from quarantine)")

    aigw_quarantine_refs: list[tuple[str, list[str]]] = []
    if args.check_aigw_refs and quarantine:
        refs = find_image_references(REPO_ROOT)
        for q_path in sorted(quarantine):
            aigw_pages = [doc for doc in refs.get(q_path, []) if doc.startswith("aigw/")]
            if aigw_pages:
                aigw_quarantine_refs.append((q_path, aigw_pages))

    if args.as_json:
        report = {
            "scanned": len(results),
            "new_failures": [
                {
                    "path": r.path,
                    "sha256": r.sha256,
                    "matches": [m.__dict__ for m in r.matches],
                }
                for r in new_failures
            ],
            "hash_mismatches": [
                {
                    "path": r.path,
                    "expected_sha256": exp,
                    "actual_sha256": r.sha256,
                    "matches": [m.__dict__ for m in r.matches],
                }
                for r, exp in hash_mismatches
            ],
            "quarantined_hits": [r.path for r in quarantined_hits],
            "stale_quarantine": stale_quarantine,
            "aigw_quarantine_refs": [
                {"path": p, "pages": pages} for p, pages in aigw_quarantine_refs
            ],
            "errors": [{"path": r.path, "error": r.error} for r in errors],
        }
        print(json.dumps(report, indent=2))
    else:
        print(
            f"Scanned {len(results) + len(skipped_quarantined)} image(s): "
            f"{len(new_failures)} unquarantined failure(s), "
            f"{len(hash_mismatches)} modified quarantined image(s) still failing, "
            f"{len(quarantined_hits)} quarantined, "
            f"{len(errors)} OCR error(s)."
        )
        if args.all and quarantined_hits:
            print("\nQuarantined images (known legacy failures):")
            for r in quarantined_hits:
                ids = ", ".join(m.rule_id for m in r.matches)
                print(f"  [quarantined] {r.path} ({ids})")
        if new_failures:
            print("\nFAIL — Unquarantined images matching denylist (re-capture in a clean synthetic tenant):")
            for r in new_failures:
                print(f"  {r.path}")
                for m in r.matches:
                    print(f"    - [{m.rule_id}] {m.label}: ...{m.snippet}...")
        if hash_mismatches:
            print("\nFAIL — Quarantined images were modified but still match the denylist:")
            for r, exp in hash_mismatches:
                print(f"  {r.path} (expected {exp[:12]}, got {r.sha256[:12]})")
                for m in r.matches:
                    print(f"    - [{m.rule_id}] {m.label}: ...{m.snippet}...")
        if aigw_quarantine_refs:
            print("\nFAIL — Quarantined images are referenced by aigw/ pages (remove reference or re-capture in clean tenant):")
            for q_path, pages in aigw_quarantine_refs:
                print(f"  {q_path} -> {', '.join(pages)}")
        if stale_quarantine:
            print("\nFAIL — Stale quarantine entries (clean up aigw/scripts/screenshot_quarantine.json):")
            for s in stale_quarantine:
                print(f"  - {s}")
        if errors:
            print("\nWARN — OCR errors:")
            for r in errors:
                print(f"  - {r.path}: {r.error}")

    if new_failures or hash_mismatches or stale_quarantine or aigw_quarantine_refs:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

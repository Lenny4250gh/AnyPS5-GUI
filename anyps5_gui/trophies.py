"""Read PS5 trophy definitions (names, grades, icons) from app0/sce_sys/trophy2/trophyNN.ucp
and merge unlock state from <pkg>/_trophy.

The .ucp layout matches AnyPS5 libSceNpTrophy2 (big-endian header + TOC of named files).
Unlocked ids come from the same formats as report.trophy_summary (PS5 .txt / PS4 trophyNN.<user>).
"""

from __future__ import annotations

import base64
import json
import os
import re
import struct

from .settings import hidden_error
from .report import trophy_summary

UCP_MAGIC = 0xB228C60A
UCP_VERSION = 1
UCP_HEADER_SIZE = 0x40
UCP_TOC_HEADER_SIZE = 0x20
UCP_ENTRY_SIZE = 0x40
UCP_NAME_SIZE = 0x20
UCP_MAX_ENTRIES = 4096

GRADE_LABELS = {"P": "Platinum", "G": "Gold", "S": "Silver", "B": "Bronze"}
GRADE_ORDER = {"P": 0, "G": 1, "S": 2, "B": 3}


def _be_u32(data: bytes, off: int) -> int:
  return struct.unpack_from(">I", data, off)[0]


def _be_u64(data: bytes, off: int) -> int:
  return struct.unpack_from(">Q", data, off)[0]


def read_ucp(data: bytes) -> dict[str, bytes]:
  """Parse a trophyNN.ucp / udsNN.ucp container into {filename: bytes}."""
  if len(data) < UCP_HEADER_SIZE:
    raise ValueError("UCP too small for header")
  magic = _be_u32(data, 0)
  if magic != UCP_MAGIC:
    raise ValueError("not a UCP file (bad magic)")
  version = _be_u32(data, 4)
  if version != UCP_VERSION:
    raise ValueError("unsupported UCP version %s" % version)
  size = _be_u64(data, 8)
  if size < UCP_HEADER_SIZE or size > len(data):
    raise ValueError("UCP size field out of range")
  count = _be_u32(data, 0x10)
  if count > UCP_MAX_ENTRIES:
    raise ValueError("too many UCP entries")
  toc = _be_u32(data, 0x14)
  if toc > size or UCP_TOC_HEADER_SIZE + count * UCP_ENTRY_SIZE > size - toc:
    raise ValueError("UCP table of contents out of range")
  files: dict[str, bytes] = {}
  for index in range(count):
    entry = toc + UCP_TOC_HEADER_SIZE + index * UCP_ENTRY_SIZE
    name_raw = data[entry:entry + UCP_NAME_SIZE]
    name = name_raw.split(b"\0", 1)[0].decode("ascii", "replace")
    offset = _be_u64(data, entry + UCP_NAME_SIZE)
    length = _be_u64(data, entry + UCP_NAME_SIZE + 8)
    if offset > size or length > size - offset:
      raise ValueError('UCP file "%s" out of range' % name)
    files[name] = data[offset:offset + length]
  return files


def _find_trophy_ucp(pkg: str) -> tuple[str, str]:
  """Return (path, service_label) for the first trophyNN.ucp under the package, or (\"\", \"\")."""
  roots = [
    os.path.join(pkg, "app0", "sce_sys", "trophy2"),
    os.path.join(pkg, "sce_sys", "trophy2"),  # folder dump
  ]
  for base in roots:
    if not os.path.isdir(base):
      continue
    try:
      names = sorted(os.listdir(base))
    except OSError:
      continue
    for n in names:
      m = re.fullmatch(r"trophy(\d{2})\.ucp", n, re.I)
      if m and os.path.isfile(os.path.join(base, n)):
        return os.path.join(base, n), m.group(1)
  return "", ""


def _png_data_uri(raw: bytes) -> str:
  if not raw or len(raw) > 2 * 1024 * 1024:
    return ""
  if not raw.startswith(b"\x89PNG"):
    return ""
  return "data:image/png;base64," + base64.b64encode(raw).decode("ascii")


def _unlocked_ids(pkg: str) -> set[int]:
  """Set of unlocked trophy ids from <pkg>/_trophy (same rules as trophy_summary)."""
  ids: set[int] = set()
  d = os.path.join(pkg, "_trophy")
  if not os.path.isdir(d):
    return ids
  try:
    names = os.listdir(d)
  except OSError:
    return ids
  for name in names:
    path = os.path.join(d, name)
    if not os.path.isfile(path) or name.endswith(".tmp") or name.endswith(".stats.txt"):
      continue
    ps5 = name.endswith(".txt")
    ps4 = re.fullmatch(r"trophy\d+\.-?\d+", name) is not None
    if not (ps5 or ps4):
      continue
    try:
      with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
          parts = line.split()
          if ps5 and len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            ids.add(int(parts[0]))
          elif ps4 and len(parts) == 1 and parts[0].isdigit():
            ids.add(int(parts[0]))
    except OSError:
      continue
  return ids


def _pick_language(files: dict[str, bytes], preferred: str = "") -> str:
  """Choose tropmeta_<lang>.json language: preferred, en-US, defaultLanguage from tropconf, else first."""
  available = []
  for name in files:
    m = re.fullmatch(r"tropmeta_(.+)\.json", name)
    if m:
      available.append(m.group(1))
  if not available:
    return ""
  candidates = []
  if preferred:
    candidates.append(preferred)
  candidates.append("en-US")
  conf_raw = files.get("tropconf.json")
  if conf_raw:
    try:
      conf = json.loads(conf_raw.decode("utf-8"))
      dl = conf.get("defaultLanguage")
      if isinstance(dl, str) and dl:
        candidates.append(dl)
    except Exception:
      pass
  for c in candidates:
    if c in available:
      return c
  return available[0]


def load_trophy_set(pkg: str, language: str = "") -> dict:
  """Full trophy set for a converted package (or folder dump with sce_sys/trophy2).

  Returns {
    ok, error, title, language, ucp, label,
    unlocked, total,
    summary (from trophy_summary),
    trophies: [{id, name, detail, grade, grade_label, group_id, hidden, unlocked, icon_uri}],
  }
  """
  out = {
    "ok": False,
    "error": "",
    "title": "",
    "language": "",
    "ucp": "",
    "label": "",
    "unlocked": 0,
    "total": 0,
    "summary": trophy_summary(pkg),
    "trophies": [],
  }
  if not pkg or not os.path.isdir(pkg):
    out["error"] = "Package folder not found."
    return out
  ucp_path, label = _find_trophy_ucp(pkg)
  if not ucp_path:
    out["error"] = "No trophy00.ucp found under sce_sys/trophy2 (this title has no PS5 trophy pack, or it is missing from the dump)."
    # Still return unlock counts if any
    out["unlocked"] = out["summary"].get("unlocked") or 0
    return out
  out["ucp"] = ucp_path
  out["label"] = label
  try:
    with open(ucp_path, "rb") as fh:
      raw = fh.read()
    files = read_ucp(raw)
  except Exception as e:
    hidden_error("load_trophy_set ucp", e)
    out["error"] = "Unable to read trophy pack: %s" % e
    return out
  conf_raw = files.get("tropconf.json")
  if not conf_raw:
    out["error"] = "trophy pack has no tropconf.json."
    return out
  try:
    conf = json.loads(conf_raw.decode("utf-8"))
  except Exception as e:
    out["error"] = "tropconf.json is not valid JSON: %s" % e
    return out
  lang = _pick_language(files, language)
  out["language"] = lang
  meta = {}
  if lang:
    meta_raw = files.get("tropmeta_%s.json" % lang)
    if meta_raw:
      try:
        meta = json.loads(meta_raw.decode("utf-8"))
      except Exception as e:
        hidden_error("load_trophy_set meta", e)
        meta = {}
  metadata = meta.get("metadata") if isinstance(meta.get("metadata"), dict) else {}
  title_md = metadata.get("titleMetadata") if isinstance(metadata.get("titleMetadata"), dict) else {}
  out["title"] = str(title_md.get("name") or "").strip()
  texts_by_id: dict[int, dict] = {}
  for item in metadata.get("trophyMetadata") or []:
    if not isinstance(item, dict):
      continue
    tid = item.get("id")
    if isinstance(tid, int) or (isinstance(tid, str) and tid.isdigit()):
      texts_by_id[int(tid)] = item
  unlocked = _unlocked_ids(pkg)
  trophies_conf = conf.get("trophies") if isinstance(conf.get("trophies"), list) else []
  rows = []
  for index, definition in enumerate(trophies_conf):
    if not isinstance(definition, dict):
      continue
    tid = definition.get("id")
    if isinstance(tid, str) and tid.isdigit():
      tid = int(tid)
    if not isinstance(tid, int):
      tid = index
    grade = str(definition.get("grade") or "B").upper()[:1]
    if grade not in GRADE_LABELS:
      grade = "B"
    group_id = definition.get("groupId")
    if not isinstance(group_id, int):
      group_id = -1
    hidden = bool(definition.get("hidden"))
    text = texts_by_id.get(tid) or {}
    name = str(text.get("name") or "").strip() or ("Trophy %s" % tid)
    detail = str(text.get("detail") or "").strip()
    # Prefer tropNNNN.png; fall back to language-suffixed names if present
    icon_uri = ""
    for key in ("trop%04d.png" % tid, "trop%04d.png" % index):
      if key in files:
        icon_uri = _png_data_uri(files[key])
        if icon_uri:
          break
    is_unlocked = tid in unlocked
    # Hidden trophies that are still locked: show placeholder name
    if hidden and not is_unlocked:
      name = "Hidden trophy"
      detail = ""
    rows.append({
      "id": tid,
      "name": name,
      "detail": detail,
      "grade": grade,
      "grade_label": GRADE_LABELS.get(grade, grade),
      "group_id": group_id,
      "hidden": hidden,
      "unlocked": is_unlocked,
      "icon_uri": icon_uri,
    })
  rows.sort(key=lambda r: (0 if r["unlocked"] else 1, GRADE_ORDER.get(r["grade"], 9), r["id"]))
  out["trophies"] = rows
  out["total"] = len(rows)
  out["unlocked"] = sum(1 for r in rows if r["unlocked"])
  out["ok"] = True
  out["error"] = ""
  return out

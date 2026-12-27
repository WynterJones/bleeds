"""Deterministic 80-issue Beads JSONL backup fixture for reproducible Bleeds benchmarks."""
from __future__ import annotations

import json
import pathlib


def generate_benchmark_backup(backup_dir: pathlib.Path, count: int = 80, prefix: str = "bm") -> None:
    """Create a realistic legacy bd JSONL backup directory with epics, deps, labels, and comments."""
    backup_dir.mkdir(parents=True, exist_ok=True)
    issues: list[dict] = []
    deps: list[dict] = []
    labels: list[dict] = []
    comments: list[dict] = []

    lanes = [
        ("api", "src/api/**"),
        ("ui", "src/ui/**"),
        ("store", "src/store/**"),
        ("cli", "src/cli/**"),
        ("docs", "docs/**"),
    ]
    types = ["task", "bug", "feature", "chore"]

    epic_ids: list[str] = []
    for e in range(4):
        eid = f"{prefix}-e{e}"
        epic_ids.append(eid)
        ts = f"2026-11-{10 + e:02d}T09:00:00Z"
        issues.append({
            "id": eid,
            "title": f"Milestone {e + 1}: Core Subsystem",
            "description": f"Tracking epic for milestone {e + 1}.",
            "status": "open" if e < 3 else "closed",
            "priority": 1,
            "issue_type": "epic",
            "owner": "dev@example.com",
            "created_by": "bench",
            "created_at": ts,
            "updated_at": ts,
            "closed_at": ts if e == 3 else None,
            "close_reason": "Completed" if e == 3 else "",
        })
        labels.append({"issue_id": eid, "label": f"m{e + 1}"})

    for i in range(count - len(epic_ids)):
        iid = f"{prefix}-t{i:03d}"
        epic = epic_ids[i % len(epic_ids)]
        lane_name, lane_path = lanes[i % len(lanes)]
        itype = types[i % len(types)]
        day = 1 + (i % 25)
        ts = f"2026-12-{day:02d}T{(i % 20):02d}:15:00Z"

        if i < 28:
            status = "closed"
        elif i < 34:
            status = "in_progress"
        elif i < 38:
            status = "deferred"
        else:
            status = "open"

        issues.append({
            "id": iid,
            "title": f"Implement {lane_name} step {i:03d}",
            "description": f"Lane: {lane_name}\nPaths: {lane_path}\nWork item {i:03d}.",
            "status": status,
            "priority": i % 4,
            "issue_type": itype,
            "assignee": "agent-1" if status == "in_progress" else None,
            "owner": "dev@example.com",
            "created_by": "bench",
            "defer_until": "2029-01-01T00:00:00Z" if status == "deferred" else "",
            "created_at": ts,
            "updated_at": ts,
            "closed_at": ts if status == "closed" else None,
            "close_reason": "Done" if status == "closed" else "",
        })
        deps.append({"issue_id": iid, "depends_on_id": epic, "type": "parent-child", "created_at": ts})
        if i >= 45 and (i % 3 == 0):
            blocker = f"{prefix}-t{i - 10:03d}"
            deps.append({"issue_id": iid, "depends_on_id": blocker, "type": "blocks", "created_at": ts})
        labels.append({"issue_id": iid, "label": lane_name})
        if i % 8 == 0:
            comments.append({"issue_id": iid, "author": "bench", "body": f"Verified benchmark note {i}", "created_at": ts})

    (backup_dir / "issues.jsonl").write_text("\n".join(json.dumps(x) for x in issues) + "\n", encoding="utf-8")
    (backup_dir / "dependencies.jsonl").write_text("\n".join(json.dumps(x) for x in deps) + "\n", encoding="utf-8")
    (backup_dir / "labels.jsonl").write_text("\n".join(json.dumps(x) for x in labels) + "\n", encoding="utf-8")
    (backup_dir / "comments.jsonl").write_text("\n".join(json.dumps(x) for x in comments) + "\n", encoding="utf-8")
    (backup_dir / "config.jsonl").write_text(json.dumps({"key": "issue_prefix", "value": prefix}) + "\n", encoding="utf-8")

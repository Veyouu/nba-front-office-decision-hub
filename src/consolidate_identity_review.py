"""Consolidate identity leads for review; never produce an approved salary join."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IDENTITY = ROOT / "data/processed/identity"
ARC = ROOT / "data/processed/luma_powerbi/arc_v2_player_season.csv"


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def key(row):
    return (row["season"], row["salary_name"], row["salary_team"])


def consolidate(base, leads, arc):
    """Keep every source candidate and flag conflicts and many-to-one keys."""
    base_keys = [key(row) for row in base]
    if len(set(base_keys)) != len(base_keys):
        raise ValueError("Salary review keys are not unique; investigate before matching")
    candidates = defaultdict(lambda: defaultdict(set))
    for row in base:
        if row["candidate_nba_id"]:
            candidates[key(row)][row["candidate_nba_id"]].add("same_season_exact")
    for label, rows, id_column in leads:
        for row in rows:
            k = key(row)
            if k not in set(base_keys):
                raise ValueError(f"Lead absent from original salary review: {k}")
            player_id = row[id_column].strip()
            if player_id:
                candidates[k][player_id].add(label)
    arc_keys = {(row["season"], row["player_id"]) for row in arc}
    if len(arc_keys) != len(arc):
        raise ValueError("ARC contains duplicated player-season keys")
    single = {k: next(iter(v)) for k, v in candidates.items() if len(v) == 1}
    usage = Counter((k[0], player_id) for k, player_id in single.items())
    output = []
    for row in base:
        k = key(row)
        ids = candidates[k]
        chosen = single.get(k, "")
        output.append({
            "season": k[0], "salary_name": k[1], "salary_team": k[2],
            "candidate_ids": "|".join(sorted(ids)),
            "evidence_types": "|".join(sorted({label for labels in ids.values() for label in labels})),
            "candidate_count": len(ids),
            "same_player_season_collision": "yes" if chosen and usage[(k[0], chosen)] > 1 else "no",
            "candidate_in_arc_same_season": ("yes" if (k[0], chosen) in arc_keys else "no") if chosen else "unknown",
            "original_team_evidence": row["team_evidence"],
            "status": "candidate_only_not_approved",
        })
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists() or args.summary.exists() or args.output == args.summary:
        raise FileExistsError("Choose two distinct new output paths; existing files are preserved")
    leads = [
        ("alias_1", read(IDENTITY / "researched_aliases.csv"), "nba_id"),
        ("alias_2", read(IDENTITY / "researched_aliases_additional.csv"), "nba_id"),
        ("cross_season_exact", read(IDENTITY / "cross_season_name_review.csv"), "candidate_id"),
        ("research_22", read(IDENTITY / "researched_remaining_v2_2026-12-09.csv"), "suggested_nba_id"),
    ]
    rows = consolidate(read(IDENTITY / "salary_identity_review.csv"), leads, read(ARC))
    summary = {"rows": len(rows), "candidate_count": dict(Counter(str(r["candidate_count"]) for r in rows)),
               "collision_rows": sum(r["same_player_season_collision"] == "yes" for r in rows),
               "arc_same_season": dict(Counter(r["candidate_in_arc_same_season"] for r in rows)),
               "status": "review_only_not_an_approved_join"}
    with args.output.open("x", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    with args.summary.open("x", encoding="utf-8") as target:
        json.dump(summary, target, indent=2, sort_keys=True)
        target.write("\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

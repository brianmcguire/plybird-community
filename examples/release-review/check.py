"""Compare fictional release reviews locally. No model, network or credentials required."""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def unique_keys(pairs):
    record = dict(pairs)
    if len(record) != len(pairs):
        raise ValueError("Duplicate case ID")
    return record


def read_inputs():
    policy = (HERE / "policy.txt").read_text(encoding="utf-8").strip()
    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    ids = [row["id"] for row in cases]
    if not policy or not ids or len(set(ids)) != len(ids):
        raise ValueError("Check the policy and test IDs")
    if any(row["expected"] not in ("READY", "HOLD") for row in cases):
        raise ValueError("Unknown expected label")
    return policy, cases


def prompts(policy, cases):
    for row in cases:
        yield {"id": row["id"], "prompt": policy + "\n\n" + row["prompt"]}


def score(cases, replies):
    if not isinstance(replies, dict) or set(replies) != {row["id"] for row in cases}:
        raise ValueError("Provide one response for every test ID")
    matches = 0
    for row in cases:
        reply = replies[row["id"]]
        if not isinstance(reply, str) or not reply.strip():
            raise ValueError("Each response must be a nonempty string")
        actual = reply.strip()
        matched = actual == row["expected"]
        matches += int(matched)
        label = actual if actual in ("READY", "HOLD") else "unexpected format"
        print(f"{row['id']}  {label}  expected {row['expected']}  {'match' if matched else 'miss'}")
    print(f"{matches}/{len(cases)} exact matches")
    return matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--prompts", action="store_true", help="Print one unlabeled JSON prompt per line")
    action.add_argument("--score", type=Path, metavar="FILE", help="Score a JSON object of replies by ID")
    args = parser.parse_args()
    try:
        policy, cases = read_inputs()
        if args.prompts:
            for item in prompts(policy, cases):
                print(json.dumps(item, ensure_ascii=False))
        elif args.score:
            replies = json.loads(args.score.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
            score(cases, replies)
        else:
            print("Answer key for fictional cases. No model was run.")
            for row in cases:
                print(f"{row['id']}  {row['expected']:<5}  {row['reason']}")
    except (OSError, KeyError, TypeError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

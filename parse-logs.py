from __future__ import annotations

import sys
from typing import Dict, List, Optional

SUPPORTED_LEVELS = {"INFO", "DEBUG", "ERROR", "WARNING"}


def parse_log_line(line: str) -> Optional[dict]:
    parts = line.strip().split(maxsplit=3)
    if len(parts) < 4:
        return None

    date, time, level, message = parts
    level_up = level.upper()

    if level_up not in SUPPORTED_LEVELS:
        return None

    return {"date": date, "time": time, "level": level_up, "message": message}


def load_logs(file_path: str) -> List[dict]:
    logs: List[dict] = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            parsed = [parse_log_line(line) for line in f]
            logs = [item for item in parsed if item is not None]
    except FileNotFoundError:
        print(f"Error: file not found: {file_path}")
        sys.exit(1)
    except OSError as exc:
        print(f"Error: cannot read file {file_path}: {exc}")
        sys.exit(1)

    return logs


def filter_logs_by_level(logs: List[dict], level: str) -> List[dict]:
    level_up = level.upper()

    return list(filter(lambda item: item.get("level") == level_up, logs))


def count_logs_by_level(logs: List[dict]) -> Dict[str, int]:
    counts: Dict[str, int] = {lvl: 0 for lvl in SUPPORTED_LEVELS}
    for item in logs:
        lvl = item.get("level")
        if lvl in counts:
            counts[lvl] += 1
    return counts


def display_log_counts(counts: Dict[str, int]) -> None:
    header_left = "Log level"
    header_right = "Count"

    print(f"{header_left:<16} | {header_right}")
    print("-" * 17 + "|" + "-" * 10)

    order = ["INFO", "DEBUG", "ERROR", "WARNING"]
    for level in order:
        print(f"{level:<16} | {counts.get(level, 0)}")


def display_level_details(filtered: List[dict], level: str) -> None:
    level_up = level.upper()
    print(f"\nLog details for level '{level_up}':")
    if not filtered:
        print("(no entries for this level)")
        return

    for item in filtered:
        print(f"{item['date']} {item['time']} - {item['message']}")


def main(argv: List[str]) -> None:
    if len(argv) < 2:
        print("Usage: make run parse-logs [level]")
        sys.exit(1)

    file_path = argv[1]
    level_arg = argv[2] if len(argv) >= 3 else None

    logs = load_logs(file_path)
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level_arg:
        level_up = level_arg.upper()
        if level_up not in SUPPORTED_LEVELS:
            supported = ", ".join(sorted(SUPPORTED_LEVELS))
            print(f"\nError: unsupported level '{level_arg}'. Supported: {supported}")
            sys.exit(1)

        filtered = filter_logs_by_level(logs, level_up)
        display_level_details(filtered, level_up)



main(sys.argv)
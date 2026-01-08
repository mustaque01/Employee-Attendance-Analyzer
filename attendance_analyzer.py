from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple, Optional
import sys

# Constants
LATE_THRESHOLD_MINUTES = 9 * 60 + 30  # 09:30 in minutes from midnight


@dataclass
class AttendanceRecord:
    employee_id: str
    login: str
    logout: str
    is_valid: bool
    total_minutes: int = 0
    status: str = "INVALID ENTRY"


def parse_time(time_str: str) -> Optional[int]:
    """Parse HH:MM into total minutes from midnight; return None on invalid format."""
    parts = time_str.split(":")
    if len(parts) != 2:
        return None
    hour_str, minute_str = parts
    if not (hour_str.isdigit() and minute_str.isdigit()):
        return None
    hour, minute = int(hour_str), int(minute_str)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None
    return hour * 60 + minute


def compute_attendance(employee_id: str, login: str, logout: str) -> AttendanceRecord:
    login_minutes = parse_time(login)
    logout_minutes = parse_time(logout)

    if login_minutes is None or logout_minutes is None or logout_minutes <= login_minutes:
        return AttendanceRecord(employee_id, login, logout, False)

    total_minutes = logout_minutes - login_minutes
    status = "LATE" if login_minutes > LATE_THRESHOLD_MINUTES else "ON TIME"

    return AttendanceRecord(
        employee_id=employee_id,
        login=login,
        logout=logout,
        is_valid=True,
        total_minutes=total_minutes,
        status=status,
    )


def format_duration(minutes: int) -> str:
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours} hrs {mins} mins"


def generate_report(records: List[AttendanceRecord]) -> str:
    lines: List[str] = []
    for record in records:
        lines.append(f"Employee ID: {record.employee_id}")
        if not record.is_valid:
            lines.append("Status: INVALID ENTRY")
        else:
            lines.append(f"Working Hours: {format_duration(record.total_minutes)}")
            lines.append(f"Attendance: {record.status}")
        lines.append("")  # blank line between employees
    return "\n".join(lines).rstrip()


def parse_input(lines: List[str]) -> List[Tuple[str, str, str]]:
    results: List[Tuple[str, str, str]] = []
    for line in lines:
        if not line.strip():
            continue
        parts = line.strip().split()
        if len(parts) != 3:
            # malformed entry, mark as invalid using placeholders
            results.append((parts[0] if parts else "", "", ""))
            continue
        results.append((parts[0], parts[1], parts[2]))
    return results


def main() -> None:
    raw_lines = [line.rstrip("\n") for line in sys.stdin.readlines()]
    if not raw_lines:
        print("No input provided.")
        return

    try:
        expected_count = int(raw_lines[0].strip())
        input_rows = raw_lines[1:]
    except ValueError:
        expected_count = None
        input_rows = raw_lines

    parsed_rows = parse_input(input_rows)

    records: List[AttendanceRecord] = []
    for row in parsed_rows:
        employee_id, login, logout = row
        records.append(compute_attendance(employee_id, login, logout))

    if expected_count is not None and expected_count != len(records):
        sys.stderr.write(
            f"Warning: expected {expected_count} entries but received {len(records)}.\n"
        )

    report = generate_report(records)
    print(report)


if __name__ == "__main__":
    main()

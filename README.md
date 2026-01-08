# Employee Attendance Analyzer

A small CLI utility to validate daily attendance entries, compute working hours, and flag late logins.

## Requirements
- Python 3.8+

## Usage
1) From the project root:
```
python attendance_analyzer.py < input.txt
```
2) Input format:
- Optional first line: number of employee rows.
- Subsequent lines: `EMP_ID LOGIN_TIME LOGOUT_TIME` (24-hour `HH:MM`).

Example `input.txt`:
```
3
E101 09:15 17:30
E102 09:45 18:10
E103 10:00 09:00
```

## Output
- For each employee: ID, working hours, attendance status (`ON TIME`, `LATE`, or `INVALID ENTRY`).
- If the optional count does not match the provided rows, a warning is written to stderr.

Sample output:
```
Employee ID: E101
Working Hours: 8 hrs 15 mins
Attendance: ON TIME

Employee ID: E102
Working Hours: 8 hrs 25 mins
Attendance: LATE

Employee ID: E103
Status: INVALID ENTRY
```

## Notes
- A record is invalid if times are not `HH:MM` or logout is not after login.
- Late threshold is 09:30.

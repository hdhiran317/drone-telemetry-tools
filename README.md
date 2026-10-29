# drone-telemetry-tools

Small utilities for pulling apart drone telemetry logs and doing the boring
math around them. Written in Python and C; nothing here is flight-critical.

## Contents

- `py/telemetry_parse.py` - turn a CSV telemetry dump into per-flight summaries
- `py/geo.py` - distance/bearing helpers for lat/lon pairs
- `c/src/pid.c` - plain C PID loop, used from a small test harness

## Notes

Logs are expected as CSV with `t,lat,lon,alt,roll,pitch,yaw` columns. The
parser does not interpolate; gaps are reported rather than filled.

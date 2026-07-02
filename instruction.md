# Summarize an access log

An Apache-style access log is at `/app/access.log`. Parse it and write a JSON
summary to `/app/report.json`.

Each log line looks like:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

The client IP is the first whitespace-separated field, and the requested path is
the second token inside the quoted request line (after the HTTP method).

## Output

Write `/app/report.json` as a single JSON object with exactly these keys:

- `total_requests` (integer): the number of non-empty log lines.
- `unique_ips` (integer): the count of distinct client IP addresses.
- `top_path` (string): the request path that appears most often. If several
  paths tie, any one of the most frequent is acceptable.

Example shape (values illustrative, not the answer):

```json
{"total_requests": 10, "unique_ips": 4, "top_path": "/index.html"}
```

## Success criteria

1. The file `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IPs in the log.
4. `top_path` is the most frequently requested path in the log.

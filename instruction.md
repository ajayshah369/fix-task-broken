# Access-log summary report

An Apache-style access log sits in your working directory at `access.log`
(absolute path `/app/access.log`). Parse it and write a small JSON summary of
the traffic.

Save the summary to `/app/report.json` as a **single JSON object** with exactly
these three fields:

- `total_requests` (integer): the total number of requests in the log — one per
  non-empty line.
- `unique_ips` (integer): the number of distinct client IP addresses. The client
  IP is the first whitespace-separated field on each line.
- `top_path` (string): the request path that appears most often. The path is the
  second token inside the quoted request line, e.g. `/index.html` in
  `"GET /index.html HTTP/1.1"`.

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of requests in `access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in `access.log`.
4. `top_path` equals the most frequently requested path in `access.log`.

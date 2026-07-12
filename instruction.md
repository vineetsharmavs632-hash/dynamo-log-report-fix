Read `/app/access.log` and generate a JSON report at `/app/report.json`.

The report must contain exactly these fields:

1. `total_requests` – total number of log entries.
2. `unique_ips` – number of unique client IP addresses.
3. `top_path` – the request path that appears most frequently.

Write valid JSON to `/app/report.json`.

Your output must satisfy all of the above criteria.

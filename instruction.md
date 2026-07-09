There is an Apache-style access log in the working directory named `access.log`.

Read the log and generate a JSON report at `/app/out.json` containing exactly these fields:

- `total_requests`: the total number of requests in the log.
- `unique_ips`: the number of unique client IP addresses.
- `top_path`: the request path that appears most frequently.

The output must be valid JSON and use the field names shown above.
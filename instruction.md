There is an Apache-style access log at /app/access.log. Analyze the traffic and save
your findings to /app/report.json.

Success criteria (checked by the verifier):

1. /app/report.json exists, is non-empty, and contains a single JSON object.
2. The object includes these three fields: "total_requests", "unique_ips", "top_path".
3. "total_requests" is an integer: the total number of requests (non-blank log lines)
   in access.log.
4. "unique_ips" is an integer: the number of distinct client IP addresses (the first
   field of each log line).
5. "top_path" is a string: the single most frequently requested URL path (e.g.
   "/index.html").

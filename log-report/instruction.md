There is an access log at /app/access.log in Apache-style combined log
format (one request per line, client IP as the first field, HTTP method
and path inside the quoted request string).

Analyze it and write a JSON summary report to /app/report.json with
exactly these three fields:

  - total_requests: integer, the total number of log lines (requests) in the file
  - unique_ips: integer, the number of distinct client IP addresses that appear
  - top_path: string, the request path (e.g. "/index.html") that appears most often; if there is a tie, any one of the tied paths is acceptable

Your solution is correct if all of the following hold:

1. /app/report.json exists and contains valid JSON with exactly the keys
   total_requests, unique_ips, and top_path (no extra or missing keys).
2. total_requests equals the exact count of request lines in /app/access.log.
3. unique_ips equals the exact count of distinct client IP addresses across
   all lines.
4. top_path equals the path with the highest request count in the log.

Write only to /app/report.json.

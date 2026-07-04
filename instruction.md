There is an Apache/nginx access log at /app/access.log. Each line looks like:

192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Parse it and write a JSON summary to /app/report.json. That file must be a single JSON object with exactly three keys: total_requests, unique_ips, and top_path. total_requests is the number of non-blank request lines in the log. unique_ips is the number of distinct client IP addresses, where the client IP is the first whitespace-separated field on each line. top_path is the request path requested most often — the path is the second token inside the quoted request line (for example /index.html in "GET /index.html HTTP/1.1"). total_requests and unique_ips are integers and top_path is a string, e.g. {"total_requests": 100, "unique_ips": 12, "top_path": "/index.html"}.

You are done when:

1. /app/report.json exists and is a single valid JSON object.
2. total_requests equals the number of non-blank request lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in the log.
4. top_path equals the most frequently requested path in the log.

### Nginx Hardening Configuration
```nginx
ssl_protocols TLSv1.2 TLSv1.3;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Content-Type-Options nosniff;
http2_max_concurrent_streams 128;
client_body_timeout 10s; client_header_timeout 10s;
```

### Fail2Ban Filter Definition
```ini
[Definition]
# Detects SQLi and directory traversal probes
failregex = ^<HOST> -.*"(GET|POST).*(\.\.|select|script).*
            ^<HOST> -.*" (444|403|400) .*
# Action: ban IPs triggering invalid frames or probe patterns
```

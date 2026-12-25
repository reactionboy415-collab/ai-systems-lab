### Nginx Hardening & Fail2Ban Rules
Add these to your Nginx `server` block for H2 and TLS security:
```nginx
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options "DENY" always;
http2_max_concurrent_streams 128;
```
Define `/etc/fail2ban/filter.d/nginx-bad-req.conf`:
```ini
[Definition]
failregex = ^<HOST> - .* "(GET|POST) .* HTTP/.*" (444|400|403)
```
Enable the jail in `jail.local`:
```ini
[nginx-bad-req]
enabled = true
port = http,https
```

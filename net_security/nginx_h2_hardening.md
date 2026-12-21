### Nginx Hardening
```nginx
http2_max_concurrent_streams 64;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Content-Type-Options nosniff;
limit_req_status 429;
```
### Fail2ban Filter
```ini
[nginx-dos]
enabled = true
port = http,https
filter = nginx-limit-req
maxretry = 5
findtime = 60
bantime = 3600
```

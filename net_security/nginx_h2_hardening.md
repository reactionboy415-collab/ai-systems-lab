# Nginx H2 Security
```nginx
add_header Strict-Transport-Security "max-age=63072000" always;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers off;
# Mitigation for HTTP/2 Rapid Reset (CVE-2023-44487)
keepalive_requests 1000;
http2_max_concurrent_streams 128;
```
## Fail2Ban Jail
```ini
[nginx-retry-limit]
enabled = true
filter = nginx-limit-req
port = http,https
logpath = /var/log/nginx/error.log
maxretry = 10
findtime = 600
```

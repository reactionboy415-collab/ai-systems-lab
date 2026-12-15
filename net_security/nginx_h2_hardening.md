### Nginx Hardening & Fail2ban Integration

```nginx
# Reverse Proxy Hardening
http2_max_concurrent_streams 128;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
ssl_protocols TLSv1.2 TLSv1.3;
```

```ini
# Fail2ban rule: /etc/fail2ban/filter.d/nginx-h2-proxy.conf
[Definition]
failregex = ^<HOST> - .* "PRI \* HTTP/2\.0" 400
ignoreregex =
```

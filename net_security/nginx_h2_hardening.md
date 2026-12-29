### Nginx Hardening & Fail2Ban

```nginx
# Security Headers
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Content-Type-Options "nosniff" always;
ssl_protocols TLSv1.2 TLSv1.3;
http2_max_concurrent_streams 128;
```

```ini
# fail2ban filter: /etc/fail2ban/filter.d/nginx-hard.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST) .* HTTP/.*" (444|403)
```

Apply with: `nginx -t && systemctl reload nginx fail2ban`

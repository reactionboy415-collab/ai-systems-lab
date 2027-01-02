### Nginx Hardening & Fail2Ban

```nginx
# security.conf
http2_max_concurrent_streams 128;
ssl_protocols TLSv1.3;
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Frame-Options "DENY";
add_header Content-Security-Policy "default-src 'self';";
```

# /etc/fail2ban/filter.d/nginx-h2.conf
[Definition]
failregex = ^<HOST> .* "(GET|POST) .* HTTP/2" (444|403|400)

[Init]
journalmatch = _SYSTEMD_UNIT=nginx.service
```

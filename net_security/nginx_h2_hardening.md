### Nginx Security Hardening

```nginx
# HTTP/2 Limits and TLS Headers
http2_max_concurrent_streams 128;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options "SAMEORIGIN";
add_header X-Content-Type-Options "nosniff";
ssl_protocols TLSv1.2 TLSv1.3;
```

### Fail2Ban Configuration

File: `/etc/fail2ban/filter.d/nginx-hardened.conf`
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST) .* HTTP/.*" (444|403|401)
```

Enable in `jail.local` targeting `/var/log/nginx/access.log`.

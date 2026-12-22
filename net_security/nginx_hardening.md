### Nginx Security Hardening

```nginx
# /etc/nginx/conf.d/security.conf
http2_max_field_size 16k;
http2_max_header_size 32k;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
add_header Content-Security-Policy "default-src 'self';";
```

### Fail2Ban Filter

```ini
# /etc/fail2ban/filter.d/nginx-proxy.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (444|403|400)
```

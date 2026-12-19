### Nginx Hardening & Fail2Ban
```nginx
# /etc/nginx/conf.d/security.conf
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers off;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header Content-Security-Policy "default-src 'self'; frame-ancestors 'none';" always;
http2_max_concurrent_streams 128;
```

```ini
# /etc/fail2ban/filter.d/nginx-scan.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*(?i)(\.env|admin|config).*" 404
ignoreregex =
```

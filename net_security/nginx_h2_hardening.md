### Nginx HTTP/2 Security & Fail2ban Integration

```nginx
# Secure TLS Headers and H2 Optimization
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload";
add_header Content-Security-Policy "default-src 'self'; frame-ancestors 'none';";
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers off;
http2_max_concurrent_streams 128;
```

```ini
# Fail2ban Filter: /etc/fail2ban/filter.d/nginx-hardened.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (401|403|444)
ignoreregex =
```
Apply with `fail2ban-client reload`.

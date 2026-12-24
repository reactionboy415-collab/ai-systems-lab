### Nginx Security Hardening

#### Hardened Proxy Headers
```nginx
listen 443 ssl http2;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options SAMEORIGIN;
add_header X-Content-Type-Options nosniff;
http2_max_concurrent_streams 64;
```

#### Fail2Ban Filter Definition
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*(etc/passwd|phpmyadmin|wp-login)" 404
```

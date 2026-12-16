### Nginx Security Hardening

Enforce TLS 1.3 and HSTS headers for modern reverse proxy security:
```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.3;
    ssl_prefer_server_ciphers off;
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
}
```
Fail2ban filter for aggressive 4xx/403/444 scanning:
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (403|444|404)
```

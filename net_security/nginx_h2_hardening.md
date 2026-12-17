### Nginx Security Headers
```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers on;
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options SAMEORIGIN;
    add_header X-Content-Type-Options nosniff;
    add_header Referrer-Policy strict-origin-when-cross-origin;
}
```
### Fail2Ban Filter
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*(?:etc/passwd|wp-admin|config\.php).*$
```

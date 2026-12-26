### Nginx Security Hardening
```nginx
server {
    listen 443 ssl http2;
    add_header Strict-Transport-Security "max-age=31536000" always;
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers off;
}
```
### Fail2ban Proxy Filter
```ini
[Definition]
failregex = ^<HOST>.*"(GET|POST).*" (403|444|400)
ignoreregex =
```

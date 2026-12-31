### Nginx & Fail2Ban Hardening
```nginx
server {
  listen 443 ssl http2;
  ssl_protocols TLSv1.2 TLSv1.3;
  add_header Strict-Transport-Security "max-age=63072000" always;
  add_header X-Frame-Options "SAMEORIGIN";
  add_header Content-Security-Policy "default-src 'self';";
  location / {
    proxy_pass http://app;
  }
}
```
### Fail2Ban Filter
```ini
[Definition]
failregex = ^<HOST> - .* "(GET|POST).*" (444|403|400)
```

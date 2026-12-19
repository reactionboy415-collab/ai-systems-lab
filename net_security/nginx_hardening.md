# Hardening Nginx HTTP/2 & Fail2Ban
```nginx
server {
  listen 443 ssl http2;
  ssl_protocols TLSv1.3;
  ssl_prefer_server_ciphers on;
  add_header Strict-Transport-Security "max-age=31536000" always;
  add_header X-Content-Type-Options nosniff;
  proxy_hide_header X-Powered-By;
}
```
### Fail2Ban Filter (`nginx-auth.conf`)
```ini
[Definition]
failregex = ^<HOST> - .* "(GET|POST) .*" (403|444)
ignoreregex = 
```

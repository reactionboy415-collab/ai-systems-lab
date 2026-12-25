### Nginx Security Configuration
```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers off;
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
    add_header Referrer-Policy strict-origin-when-cross-origin;
}
```
### Fail2Ban Filter: nginx-recon.conf
```ini
[Definition]
failregex = ^<HOST> - .* "(GET|POST|HEAD) .*(wp-admin|config|\.env|etc/passwd).*" 40[34]
ignoreregex = 
```

### Nginx H2 Security & Fail2ban
```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.3;
    add_header Strict-Transport-Security "max-age=31536000" always;
    add_header X-Frame-Options SAMEORIGIN;
    add_header X-Content-Type-Options nosniff;
    location / {
        proxy_pass http://app_backend;
    }
}
```
**Fail2ban Filter:**
```ini
[Definition]
failregex = ^<HOST> .* "(GET|POST).*" (401|403|444)
```

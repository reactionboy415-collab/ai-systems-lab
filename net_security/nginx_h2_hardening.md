### Nginx Proxy Hardening
```nginx
server {
  listen 443 ssl http2;
  ssl_protocols TLSv1.3;
  add_header Strict-Transport-Security "max-age=31536000" always;
  add_header X-Frame-Options DENY;
  add_header X-Content-Type-Options nosniff;
}
```
```ini
[nginx-retry]
enabled = true
filter = nginx-4xx
logpath = /var/log/nginx/access.log
maxretry = 5
```

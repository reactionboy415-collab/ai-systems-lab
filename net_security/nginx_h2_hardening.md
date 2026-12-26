### Nginx Security
```nginx
server {
    listen 443 ssl http2;
    add_header Strict-Transport-Security "max-age=31536000" always;
    add_header X-Content-Type-Options nosniff;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers off;
}
```
### Fail2Ban Config
```ini
[nginx-retry-limit]
enabled = true
filter = nginx-botsearch
port = http,https
logpath = /var/log/nginx/access.log
maxretry = 5
bantime = 3600
```

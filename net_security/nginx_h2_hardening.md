### Nginx & Fail2Ban Hardening
```nginx
# security.conf
ssl_protocols TLSv1.2 TLSv1.3;
add_header Strict-Transport-Security "max-age=63072000";
add_header X-Content-Type-Options nosniff;
http2_push_off;
```
```ini
# nginx-jail.conf
[nginx-4xx]
enabled = true
port = http,https
filter = nginx-botsearch
logpath = /var/log/nginx/access.log
maxretry = 5
```

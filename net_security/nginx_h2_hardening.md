### Nginx Proxy Hardening
```nginx
listen 443 ssl http2;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options "DENY" always;
add_header Content-Security-Policy "default-src 'self';" always;
ssl_protocols TLSv1.2 TLSv1.3;
```
### Fail2ban Rules
```ini
[Definition]
failregex = ^<HOST> -.*" (401|403|444)

[nginx-retry]
enabled = true
logpath = /var/log/nginx/access.log
maxretry = 5
bantime = 1h
```

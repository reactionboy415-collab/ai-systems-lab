### Nginx Security Hardening & Fail2ban

Add these headers to your `server` block for TLS/H2 protection:
```nginx
listen 443 ssl http2;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options "DENY" always;
add_header X-Content-Type-Options "nosniff" always;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
```
Fail2ban jail configuration (`jail.local`):
```ini
[nginx-4xx]
enabled = true
port = http,https
filter = nginx-botsearch
logpath = /var/log/nginx/access.log
maxretry = 5
```

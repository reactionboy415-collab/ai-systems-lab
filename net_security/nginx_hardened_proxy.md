# Nginx Hardening Guide

### Hardened Proxy Configuration
```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers on;
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options SAMEORIGIN;
    add_header X-Content-Type-Options nosniff;
    add_header Content-Security-Policy "default-src 'self';";
}
```

### Fail2Ban Jail (`/etc/fail2ban/jail.d/nginx.conf`)
```ini
[nginx-forbidden]
enabled  = true
port     = http,https
filter   = nginx-auth
logpath  = /var/log/nginx/access.log
failregex = ^<HOST> -.*"(GET|POST).*" (403|444|401)
```

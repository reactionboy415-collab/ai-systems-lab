### Nginx Hardening & Fail2Ban Rules

```nginx
# Security Headers & Protocol Optimization
listen 443 ssl http2;
ssl_protocols TLSv1.2 TLSv1.3;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options DENY;
add_header Content-Security-Policy "default-src 'self';";

# Fail2Ban Filter: /etc/fail2ban/filter.d/nginx-dos.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (404|444|403|500)
ignoreregex = 

# Usage: Ban IPs exceeding 60 requests/min to restricted endpoints
# [nginx-dos]
# enabled = true
# port = http,https
# filter = nginx-dos
# logpath = /var/log/nginx/access.log
```

### Nginx Hardening & Fail2Ban

```nginx
# Security Headers & HTTP/2 Limits
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Content-Type-Options nosniff;
http2_max_concurrent_streams 128;
http2_body_preread_size 64k;

# Fail2Ban Filter: /etc/fail2ban/filter.d/nginx-scan.conf
[Definition]
failregex = ^<HOST>.*"(GET|POST|HEAD).*" (444|403|400)
```

```bash
# Jail Setup: /etc/fail2ban/jail.local
[nginx-scan]
enabled  = true
port     = http,https
filter   = nginx-scan
logpath  = /var/log/nginx/access.log
maxretry = 5
findtime = 600
```

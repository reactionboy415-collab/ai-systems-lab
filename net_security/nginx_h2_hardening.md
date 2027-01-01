### Nginx Security Hardening

```nginx
# /etc/nginx/conf.d/security.conf
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
http2 on;

# /etc/fail2ban/jail.d/nginx-proxy.conf
[nginx-req-limit]
enabled = true
filter  = nginx-limit-req
port    = http,https
logpath = /var/log/nginx/error.log
maxretry = 5
findtime = 600
bantime  = 3600
```

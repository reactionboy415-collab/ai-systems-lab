### Nginx & Fail2ban Security Hardening

```nginx
# /etc/nginx/conf.d/hardening.conf
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Frame-Options "DENY";
add_header X-Content-Type-Options "nosniff";
http2 on;

# /etc/fail2ban/filter.d/nginx-proxy.conf
[Definition]
failregex = ^<HOST> - .* "(GET|POST|HEAD) .*" (400|403|444)
ignoreregex = 

# /etc/fail2ban/jail.local
[nginx-proxy]
enabled = true
port = http,https
logpath = /var/log/nginx/access.log
```

### Nginx Hardening & Fail2Ban Filter
```nginx
# /etc/nginx/conf.d/security.conf
http2_max_concurrent_streams 128;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options "DENY";
ssl_protocols TLSv1.2 TLSv1.3;

# /etc/fail2ban/filter.d/nginx-h2-dos.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*HTTP/2.0" (400|444)
[nginx-h2-jail]
enabled = true
port = http,https
filter = nginx-h2-dos
logpath = /var/log/nginx/access.log
maxretry = 5
```

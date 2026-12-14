### Nginx Hardening Configuration
```nginx
# TLS & HTTP/2 Security Tuning
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options DENY;
http2_max_concurrent_streams 128;
```
### Fail2ban Filter
```ini
# /etc/fail2ban/filter.d/nginx-dos.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*" (444|403|400)
ignoreregex = 
```

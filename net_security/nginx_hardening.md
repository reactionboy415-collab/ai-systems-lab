### Nginx Hardening & Fail2Ban

```nginx
# /etc/nginx/conf.d/security.conf
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
http2_max_concurrent_streams 128;

# /etc/fail2ban/filter.d/nginx-badbots.conf
[Definition]
failregex = ^<HOST> -.*"GET .* HTTP/.*" (403|444|400)
ignoreregex =
```

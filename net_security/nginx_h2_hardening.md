### Nginx Hardening
```nginx
# /etc/nginx/conf.d/security.conf
http2_max_concurrent_streams 128;
http2_body_preread_size 64k;
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
```
```ini
# /etc/fail2ban/filter.d/nginx-h2-dos.conf
[Definition]
failregex = ^<HOST>.*"HTTP/2.0" (400|444)
            ^<HOST>.*"PRI \* HTTP/2.0"
ignoreregex =
```

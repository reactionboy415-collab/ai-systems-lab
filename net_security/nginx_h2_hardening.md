### Nginx Proxy Hardening & Fail2Ban Rules

```nginx
# /etc/nginx/conf.d/security.conf
http2 on;
ssl_protocols TLSv1.3;
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;

# /etc/fail2ban/filter.d/nginx-proxy.conf
[Definition]
failregex = ^<HOST> - .* "(GET|POST) .*" (401|403|444)
ignoreregex =
```

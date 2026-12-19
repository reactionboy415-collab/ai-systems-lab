### Nginx Security & Fail2ban

```nginx
# TLS/HTTP2 Hardening
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.2 TLSv1.3;
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options "DENY" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Content-Security-Policy "default-src 'self';";
}

# Fail2ban Filter Configuration (/etc/fail2ban/filter.d/nginx-proxy.conf)
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (444|400|403|404)
ignoreregex =
```

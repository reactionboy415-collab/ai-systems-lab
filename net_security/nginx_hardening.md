# Nginx H2 Hardening & Fail2ban

```nginx
# /etc/nginx/conf.d/security.conf
http2 on;
ssl_protocols TLSv1.2 TLSv1.3;
add_header Strict-Transport-Security "max-age=63072000; preload" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
add_header Referrer-Policy "no-referrer-when-downgrade" always;

# fail2ban filter definition
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*" (403|404|444)
ignoreregex =
# Usage: fail2ban-client reload
```

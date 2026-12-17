### Nginx Hardening & Fail2ban

```nginx
# Security Headers & H2 Tuning
http2_max_concurrent_streams 128;
ssl_protocols TLSv1.2 TLSv1.3;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header Content-Security-Policy "default-src 'self';" always;
add_header X-Content-Type-Options nosniff;

# Fail2ban Filter: /etc/fail2ban/filter.d/nginx-proxy.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*" (401|403|444)
            ^<HOST> -.*"(GET|POST).*" 404
ignoreregex = \\.(jpg|jpeg|png|gif|css|js)$
```

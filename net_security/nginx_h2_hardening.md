### Nginx & Fail2ban Hardening
```nginx
# SSL/HTTP2 Hardening
http2 on;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers off;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options "SAMEORIGIN";
add_header X-Content-Type-Options "nosniff";

# Fail2ban Filter (filter.d/nginx-proxy.conf)
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*" (401|403|444)
ignoreregex =
```

### Nginx Security Hardening

```nginx
# TLS & HTTP/2 Configuration
listen 443 ssl http2;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;

# Fail2ban Filter (/etc/fail2ban/filter.d/nginx-proxy.conf)
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (403|444|400) .*$
# Matches Forbidden and Malformed requests
ignoreregex = 
```

# Nginx Proxy Hardening

### Hardened TLS Config
```nginx
listen 443 ssl http2;
ssl_protocols TLSv1.2 TLSv1.3;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options "SAMEORIGIN";
add_header Content-Security-Policy "default-src 'self';";
```

### Fail2ban Filter
```ini
[Definition]
# Blocks hosts triggering 403 or 444 status codes
failregex = ^<HOST> -.*"(GET|POST).*" (403|444)
ignoreregex = 
```

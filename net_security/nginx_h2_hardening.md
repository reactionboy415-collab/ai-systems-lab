# Nginx Hardening Guide

### Nginx Proxy Config
```nginx
listen 443 ssl http2;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options SAMEORIGIN;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
```

### Fail2ban Filter (`nginx-proxy.conf`)
```ini
[Definition]
failregex = ^<HOST> .* "(GET|POST).*" (444|403|400)
datepattern = {^LN-BEG}
```

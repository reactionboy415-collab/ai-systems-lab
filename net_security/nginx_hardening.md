# Nginx & Fail2ban Hardening
```nginx
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Frame-Options "SAMEORIGIN";
add_header Content-Security-Policy "default-src 'self'";
ssl_protocols TLSv1.2 TLSv1.3;
listen 443 ssl http2;
http2_max_concurrent_streams 128;
```
### Fail2ban Filter
```ini
[Definition]
failregex = ^<HOST>.*"(GET|POST).*" (444|403|400)
```
```bash
# Apply with: fail2ban-client reload
```

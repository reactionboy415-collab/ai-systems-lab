### Nginx Security Hardening
Add these directives to your `server` block for HTTP/2 and TLS security:
```nginx
listen 443 ssl http2;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Content-Type-Options nosniff;
add_header X-Frame-Options SAMEORIGIN;
add_header Content-Security-Policy "default-src 'self';";
```
### Fail2Ban Configuration
Create `/etc/fail2ban/filter.d/nginx-hardened.conf`:
```ini
[Definition]
failregex = ^<HOST>.*"(GET|POST).*" (401|403|444|405)
ignoreregex = 
```

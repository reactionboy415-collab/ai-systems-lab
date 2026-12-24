### Nginx & Fail2Ban Hardening

```nginx
# SSL/TLS Security Headers
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers off;
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Content-Type-Options nosniff;
add_header X-Frame-Options SAMEORIGIN;

# Fail2Ban Filter Definition
# Location: /etc/fail2ban/filter.d/nginx-recon.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*(etc/passwd|phpmyadmin|\.env).*" 404
```

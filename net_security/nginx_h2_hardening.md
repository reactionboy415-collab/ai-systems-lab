### Nginx & Fail2Ban Hardening

#### Nginx Snippet
```nginx
listen 443 ssl http2;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
```

#### Fail2Ban Filter (`/etc/fail2ban/filter.d/nginx-dos.conf`)
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (404|444|403|400|500)
ignoreregex =
```

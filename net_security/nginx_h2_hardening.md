### Nginx Security & Fail2ban Configuration

```nginx
server {
    listen 443 ssl http2;
    add_header Strict-Transport-Security "max-age=63072000; includeSubDomains" always;
    add_header X-Frame-Options SAMEORIGIN;
    add_header X-Content-Type-Options nosniff;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers on;
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
}
```

### Fail2ban Filter (nginx-auth.conf)

```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST) .*HTTP/.*" 401
ignoreregex = 
```

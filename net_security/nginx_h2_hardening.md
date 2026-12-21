# Nginx HTTP/2 Security & Fail2Ban Hardening

### 1. Nginx Hardening Headers
```nginx
# Apply to server or location block
listen 443 ssl http2;
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
```

### 2. Fail2Ban Filter (`nginx-h2-dos.conf`)
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST) .* HTTP/2\.0" (444|499|408)
            ^<HOST> .* SSL_do_handshake\(\) failed
ignoreregex = 
```

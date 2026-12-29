# Nginx Hardening & Fail2Ban Configuration

### 1. Hardened Proxy Headers
```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_prefer_server_ciphers on;
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
    add_header Content-Security-Policy "default-src 'self';";
}
```

### 2. Fail2Ban Filter (`nginx-auth.conf`)
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*(?:etc/passwd|phpinfo|wp-login)" 404
            ^<HOST> -.*"(GET|POST).*" 403
```

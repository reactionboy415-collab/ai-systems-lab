# Nginx Reverse Proxy Hardening

```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
    
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;
    add_header Content-Security-Policy "default-src 'self';";

    # Fail2ban Filter (filter.d/nginx-auth.conf)
    # [Definition]
    # failregex = ^<HOST> -.*"(GET|POST).*" (401|403|444)
}
```

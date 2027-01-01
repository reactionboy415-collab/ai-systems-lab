### Nginx Security Hardening

```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.2 TLSv1.3;
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options "DENY";
    add_header Content-Security-Policy "default-src 'self';";

    location / {
        proxy_pass http://upstream_service;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

**Fail2Ban Filter (`nginx-dos.conf`):**
```ini
[Definition]
failregex = ^<HOST>.*"(GET|POST).*" (400|403|444)
```

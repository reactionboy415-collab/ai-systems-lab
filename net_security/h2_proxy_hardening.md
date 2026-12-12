### Nginx Security & Fail2Ban

```nginx
# Hardened Proxy Config
server {
    listen 443 ssl http2;
    add_header Strict-Transport-Security "max-age=31536000" always;
    add_header X-Frame-Options DENY;
    add_header Content-Security-Policy "default-src 'self'";

    location / {
        proxy_pass http://upstream_app;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header Host $host;
    }
}
```

# Fail2Ban Filter Regex
failregex = ^<HOST> -.*"(GET|POST).*" (444|403|400)

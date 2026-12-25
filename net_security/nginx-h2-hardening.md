### Nginx Hardening & Fail2Ban
```nginx
server {
    listen 443 ssl http2;
    ssl_protocols TLSv1.2 TLSv1.3;
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options DENY;
    location / {
        proxy_pass http://app_server;
    }
}
```
**Fail2Ban Filter**
`failregex = ^<HOST> -.*" (400|403|444)`

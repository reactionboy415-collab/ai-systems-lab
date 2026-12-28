# Nginx & Fail2Ban Hardening

```nginx
server {
  listen 443 ssl http2;
  ssl_protocols TLSv1.2 TLSv1.3;
  ssl_prefer_server_ciphers on;
  add_header Strict-Transport-Security "max-age=63072000" always;
  add_header X-Frame-Options DENY;
  add_header X-Content-Type-Options nosniff;
  location / {
    proxy_pass http://backend_upstream;
  }
}
```

# Fail2Ban Filter (/etc/fail2ban/filter.d/nginx-hardened.conf)
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (400|444|403|405) 
ignoreregex =

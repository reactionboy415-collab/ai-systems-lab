### Nginx H2 & Fail2Ban Hardening

```nginx
server {
  listen 443 ssl;
  http2 on;
  ssl_protocols TLSv1.2 TLSv1.3;
  add_header Strict-Transport-Security "max-age=63072000" always;
  add_header X-Frame-Options DENY;
  add_header Content-Security-Policy "frame-ancestors 'none';";

  location / {
    proxy_pass http://api_backend;
    limit_req zone=flood burst=10 nodelay;
  }
}

# Fail2Ban Filter (/etc/fail2ban/filter.d/nginx-retry.conf)
[Definition]
failregex = ^<HOST>.*"(GET|POST).*".*(403|444|400)
```

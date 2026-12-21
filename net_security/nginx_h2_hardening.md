### Nginx Proxy Security

```nginx
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header Content-Security-Policy "default-src 'self'; frame-ancestors 'none';";
add_header X-Content-Type-Options nosniff;
http2_max_concurrent_streams 128;
```

Fail2Ban Filter (`/etc/fail2ban/filter.d/nginx-hardened.conf`):

```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*(?:\.php|\.env|\.git|select%20).*" (404|403|444)
ignoreregex = 
```

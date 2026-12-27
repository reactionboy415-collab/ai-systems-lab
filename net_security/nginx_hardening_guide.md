### Nginx Security Hardening & Fail2Ban

#### 1. TLS/HTTP2 Hardening
```nginx
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;
add_header X-Frame-Options DENY;
http2_max_concurrent_streams 128;
```

#### 2. Fail2Ban Rule (`/etc/fail2ban/filter.d/nginx-proxy.conf`)
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*(?:/wp-admin|/xmlrpc|\.env)" 404
ignoreregex =
```
Apply via jail: `[nginx-proxy] enabled = true; port = http,https; filter = nginx-proxy;`

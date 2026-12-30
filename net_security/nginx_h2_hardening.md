### Nginx Security Hardening

#### TLS & HTTP/2 Config
```nginx
ssl_protocols TLSv1.3;
ssl_prefer_server_ciphers off;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options DENY;
http2_max_concurrent_streams 128;
limit_req_zone $binary_remote_addr zone=one:10m rate=10r/s;
```

#### Fail2Ban Filter (`nginx-auth.conf`)
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (444|403|400)
ignoreregex = 
# Usage: fail2ban-client set nginx-jail addline failregex
```

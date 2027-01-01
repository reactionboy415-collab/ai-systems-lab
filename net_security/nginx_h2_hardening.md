# Nginx H2 Hardening & Fail2Ban

### Hardened Proxy Headers
```nginx
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers off;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options DENY;
http2_max_concurrent_streams 64;
keepalive_requests 1000;
```

### Fail2Ban Filter: `nginx-h2-proxy.conf`
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST) .* HTTP/2\.0" 444
            ^<HOST> -.*"\x00\x00\x00\x00\x00\x00\x00\x00"
ignoreregex = 
```

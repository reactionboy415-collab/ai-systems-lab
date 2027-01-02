### Nginx H2 Hardening & Security

```nginx
# Hardened Proxy Headers & H2 Settings
http2_max_concurrent_streams 128;
http2_recv_timeout 30s;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header X-Content-Type-Options "nosniff" always;

# Fail2Ban Filter: /etc/fail2ban/filter.d/nginx-h2-proxy.conf
[Definition]
failregex = ^<HOST> -.*"POST .*HTTP/2\.0" 401
            ^<HOST> -.*"GET .*HTTP/2\.0" 444
ignoreregex =
```

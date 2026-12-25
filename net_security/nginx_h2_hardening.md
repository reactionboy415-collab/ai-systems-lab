### Hardened Nginx Reverse Proxy
```nginx
# Security Headers
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Content-Type-Options nosniff;
add_header X-Frame-Options DENY;

# H2 Hardening
http2_max_concurrent_streams 128;
http2_recv_timeout 15s;

# Fail2Ban Filter (nginx-hardened.conf)
[Definition]
failregex = ^<HOST> .* "(GET|POST).*(HTTP/1|HTTP/2)" (400|403|444)$
ignoreregex =
```

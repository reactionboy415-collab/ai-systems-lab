# Nginx H2 Hardening & Fail2Ban

## TLS & Security Headers
```nginx
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Frame-Options DENY;
add_header X-Content-Type-Options nosniff;
http2 on;
```

## Fail2Ban Filter
```ini
[Definition]
failregex = ^<HOST>.*"(GET|POST).*" (401|403|444)
ignoreregex =
```

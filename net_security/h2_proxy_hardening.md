### Nginx H2 Hardening & Fail2Ban

```nginx
# Security Headers & H2 Tuning
http2_max_concurrent_streams 128;
ssl_protocols TLSv1.2 TLSv1.3;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Content-Type-Options nosniff;
```

```ini
# /etc/fail2ban/filter.d/nginx-h2-err.conf
[Definition]
failregex = ^<HOST>.*"PRI \* HTTP/2\.0".* 400
            ^<HOST>.*SSL_do_handshake.*failed
            ^<HOST>.*keepalive_timeout.*exhausted
```

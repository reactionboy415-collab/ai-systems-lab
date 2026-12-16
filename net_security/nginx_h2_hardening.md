### Nginx Hardening & Fail2Ban Config

Add these headers to your `server` block:
```nginx
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Content-Type-Options nosniff;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
```

Fail2Ban Filter (`nginx-h2.conf`):
```ini
[Definition]
failregex = ^<HOST> -.*"PRI \* HTTP/2\.0".* 400
            ^<HOST> -.*GET .* HTTP/2\.0" 444
```
Reload: `fail2ban-client reload`

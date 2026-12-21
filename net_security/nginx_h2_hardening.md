### Nginx Security Configuration
Apply these headers within the `server` block:
```nginx
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header Content-Security-Policy "default-src 'self'";
add_header X-Frame-Options SAMEORIGIN;
```

### Fail2Ban Filter Definition
Save to `/etc/fail2ban/filter.d/nginx-auth.conf`:
```ini
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*" (401|403|444)
ignoreregex = 
```

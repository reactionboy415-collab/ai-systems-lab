### Nginx Security & Fail2Ban

```nginx
# /etc/nginx/conf.d/security.conf
http2 on;
ssl_protocols TLSv1.3;
ssl_prefer_server_ciphers off;
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header X-Content-Type-Options "nosniff" always;

# Fail2Ban Filter: /etc/fail2ban/filter.d/nginx-hardened.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST|HEAD).*" (404|444|403|400)
ignoreregex = 
```

This configuration ensures modern TLS standards and automated banning of reconnaissance bots.

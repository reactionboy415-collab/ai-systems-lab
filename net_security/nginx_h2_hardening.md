### Nginx Hardening & Fail2Ban
```nginx
# /etc/nginx/conf.d/security.conf
http2_max_concurrent_streams 128;
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Frame-Options "SAMEORIGIN";
add_header Content-Security-Policy "default-src 'self';";

# Fail2Ban Filter: /etc/fail2ban/filter.d/nginx-dos.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*HTTP/2" (444|403|401)

# Deployment instructions:
# 1. Include security.conf in the Nginx http context.
# 2. Map the Fail2Ban filter to a jail in jail.local.
# 3. Ensure log format includes the $http2 variable.
```

### Nginx Hardening & Fail2ban Configuration

```nginx
# /etc/nginx/conf.d/security.conf
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;
add_header X-Frame-Options SAMEORIGIN;
add_header X-Content-Type-Options nosniff;
add_header Content-Security-Policy "upgrade-insecure-requests";

# Fail2Ban Filter: /etc/fail2ban/filter.d/nginx-dos.conf
[Definition]
failregex = ^<HOST> -.*"(GET|POST).*HTTP.*" (404|444|403|401)
ignoreregex =
# Usage: fail2ban-client set nginx-dos addfailregex <regex>
```

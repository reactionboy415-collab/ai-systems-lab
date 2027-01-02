# Nginx H2 Hardening
```nginx
http2_max_concurrent_streams 128;
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Frame-Options DENY;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_prefer_server_ciphers on;

# Fail2Ban Jail Configuration
[nginx-dos]
enabled = true
port = http,https
filter = nginx-limit-req
logpath = /var/log/nginx/error.log
maxretry = 5
bantime = 3600
findtime = 600
```

### Nginx Security Hardening
```nginx
server {
    listen 443 ssl http2;
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options DENY;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
}
```
### Fail2Ban Filter
```ini
[nginx-hardening]
enabled = true
filter = nginx-botsearch
logpath = /var/log/nginx/error.log
maxretry = 3
findtime = 600
```

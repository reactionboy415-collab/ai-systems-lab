### Nginx Hardening & Fail2ban Integration

```nginx
# Security Headers & H2 Configuration
http2_max_concurrent_streams 128;
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
add_header X-Frame-Options DENY;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
```

```ini
# /etc/fail2ban/filter.d/nginx-h2-reset.conf
[Definition]
failregex = ^<HOST> -.*"PRI \* HTTP/2\.0".* 400
ignoreregex =
# Mitigates rapid stream resets and invalid protocol handshakes
```

### Nginx Hardening & Fail2Ban Rules

```nginx
# /etc/nginx/conf.d/hardened.conf
http2_max_concurrent_streams 128;
add_header Strict-Transport-Security "max-age=31536000" always;
add_header X-Frame-Options DENY;
ssl_protocols TLSv1.2 TLSv1.3;
ssl_ciphers ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256;
```

```ini
# /etc/fail2ban/filter.d/nginx-hardened.conf
[Definition]
failregex = ^<HOST>.*"(GET|POST).*" (401|403|444)
# Mitigates unauthorized access attempts and probes
```

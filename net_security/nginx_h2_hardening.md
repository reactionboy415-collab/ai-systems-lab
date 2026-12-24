### Nginx Security Hardening

#### Reverse Proxy HTTP/2 & TLS Headers
```nginx
# Mitigate H2 Rapid Reset & enforce security
http2_max_concurrent_streams 128;
add_header Strict-Transport-Security "max-age=63072000" always;
add_header X-Content-Type-Options nosniff;
ssl_protocols TLSv1.2 TLSv1.3;
```

#### Fail2Ban Filter (`nginx-auth.conf`)
```ini
[Definition]
# Detect common bot probing and 4xx spikes
failregex = ^<HOST> -.*"(GET|POST|HEAD) .*(/wp-admin|/\.env|/setup\.php).*" 4[0-9]{2}
ignoreregex = 
```

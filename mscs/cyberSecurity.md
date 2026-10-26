# Information Security : 
    * Information security is a way to secure data on internet. 
    
# CIA TRIAD : 
    **Confidentiality** : Data should only be accessible by someone whom that belongs to.
    **Integrity** : Data should not be altered Maliciously and accidentally. 
    **Availability** : Software or data should be available when needed.

# Security controls : 
    **Preventive**
    **Detective**
    **Corrective**
    
# Problems : 
    **Threats**
    **Vulnerability**
    **Risk**
    **Exploit**

# Ways to secure data on internet : 
    1) Authentication 
    2) Authorization 
    3) Cryptography (encryption & Description)  
    4) Hashing : Raw data into non readable format. Ir-reversible.
    

# Network security : 
    1) SSL/TLS 
    2) IPsec/ DNS security 
    3) Firewall, VPN, Proxies
    
# Application security : 
    1) Input validation, Encryption, access control.
    2) Session hijacking, CSRF, XSS, SQL injection. 
    3) Writing code that cannot be exploited. 

# Cryptography (Practical Level)
    Learn the difference between:
    Symmetric encryption (AES)
    Asymmetric encryption (RSA, ECC)
    Hashing (SHA, bcrypt, Argon2)
    Digital signatures and certificates
    Understand how to use crypto properly, not invent it yourself

# 5. Operating System & Endpoint Security
    Learn how Linux and Windows handle:
    User permissions and roles
    File system permissions
    System hardening and patching
    Malware and intrusion prevention
    Understand sandboxing and process isolation.
    
# 6. Identity, Access, and Authentication (IAM)
    Learn:
    RBAC (Role-Based Access Control)
    Principle of Least Privilege
    MFA and Single Sign-On (SSO)
    OAuth2 / OpenID Connect basics
    Understand how tokens and session lifecycles work.
    
# 7. Security Policies and Compliance
    Learn only the essentials:
    ISO/IEC 27001 – Information Security Management
    GDPR / HIPAA / PCI DSS – data protection laws
    Incident response and audit logs
    Know how to set policies for data access, backup, and retention.


# 8. Cloud & Infrastructure Security
    Understand:
    Shared responsibility model (what you vs the cloud provider secures)
    IAM roles and permissions in AWS / GCP / Azure
    Network segmentation and VPCs
    Container security (Docker, Kubernetes) basics


# 9. Incident Detection and Response
    Learn to:
    Monitor logs and alerts
    Detect intrusions or abnormal activities
    Respond to incidents (containment, investigation, recovery)
    Use SIEM tools (like Splunk, ELK, Wazuh)

# 10. Security Testing & Assessment
    Learn how security is tested:
    Vulnerability scanning
    Penetration testing
    Static/Dynamic code analysis
    Use tools like OWASP ZAP, Burp Suite, Nmap, and Metasploit (basics).


# Working of TLS & SSL : 
1) There is a CA. 
2) We ask CA to provide us certificate , public keys and private keys.
3) After we get all this private key is kept with server and public key and certificate is sent with response.
4) When browser makes request at https(443) the server sends it public key and certificate. 
5) Browser verifies the certificate 
6) Upon successful verification the browser encrypts the data with the public key of the server. 
7) Now server and client starts communication on secured connection. 



# Ways to make system secure : 
    0) Cors, SQL injection , CSRF , XSS, 
    1) Authenticate and authorization 
    2) Data protection ( Hashing and AES) 
    3) Input validation and output formatting. ( Use whitelist not blacklist) 
    4) Secure API Design. ( Rate limiting, input size limit) 
    5) Secure storage and file handling.
    6) Secure Architecture & Deployment
        Follow least privilege — apps and DBs get only the permissions they need.
        Regularly update dependencies and frameworks.
        Use WAF (Web Application Firewall) and reverse proxies (like Nginx).
        Automate vulnerability scans (OWASP ZAP, Snyk, etc.).
        📘 Goal: Reduce attack surface from infrastructure.
    7) Logging & Monitoring
        Log authentication attempts, errors, and critical actions (but not sensitive data).
        Set up alert systems for suspicious activities.
        Learn basic SIEM concepts (Security Information and Event Management).
    8) 🧩 8. OWASP Top 10 (Must Know)
        This list alone gives you 80% of what you need:
        Broken Access Control
        Cryptographic Failures
        Injection
        Insecure Design
        Security Misconfiguration
        Vulnerable Components
        Identification and Authentication Failures
        Data Integrity Failures
        Security Logging and Monitoring Failures
        SSRF (Server-Side Request Forgery)

# PyOTP : 
* pyotp provides 2FA authentication using authenticator app or simple otp transfer.
* It used HMAC(Host based message authentication code) for OTP generation and verification.

## Two F2A system : 
* generates a base32 secret. 
* stores it in user.
* asks user to save it in authenticator app.
* uses `Unix time` (unix time is same accross all device) and secret to generate HMAC-SHA
* SHA is truncated and only 6 digits number are kept
* Now 6 digits are operated using modulo and a otp is found.

## Sharing in auth app 
* Generate otp 
* generate URI 
* Generate QR 
* Scan with phone
V
* **Verification**
* When you open authenticator app 
* It uses the stored secret and the unix time to generate otp. 
* You send that otp to app server.
* app creates a otp, using stored secret and unix time. 
* If both OTP's match its a successful validation.

## Normal app : 
* Create secret 
* Save it in db of user
* use a secret and timer to generate otp 
* Send over email 
* Save user and secret to redis
* Recive back. 
* find user and secret from redis
* generate otp 
* if both of otps are same request is validated.

```py
import pyotp

secret = pyotp.base32()

otp_machine = pyotp.TOTP(secret)
otp = otp_machine.now() # generates otp

otp_machine.verify(otp) # will verify

```

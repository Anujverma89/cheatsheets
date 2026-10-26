# Authentication Software : Methods for authentication in web based application.

### 1)  Password based authentication.  
    1) Steps : 
        a) Account creation - (Signup) 
            1) name
            2) email 
            3) password
            4) account no 
            5) reset token 
            6) Role 
        b) Login : 
            1) email 
            2) password 
            3) OTP 2FA
            
            

### 2) password authentication along with Multifactor authentication.
    1) 
    
    
    
    

### 3) Third layer validation : 
    1) Hardware mac address.
    2) Whitelist the mac address.
    3) Once user request for the access the request has to be approved and whitelisted then only it will be done.
    
    
    
    
### 4) Token based authentication : 
    1) When the client validates himself.
    2) The server sents the token.
    3) That token is stored in cookie or a local storage.
    4) And is included on each request.
    5) Which is again validated by server every time.
    
    
### 5) Bio-metric authentication  







### 6) Single Sign-on authentication 






### 7) Certificate based authentication.







### 8) AI based authentication : 
    a) Detecting pattern 
    b) Deepfakes, spoofed fingerprints 
    c) Behavioral biometrics 
    
    

### 9) Post-Quantum Cryptography in Authentication Methods
    * Post quantum cryptography is a way to work with security mechanism which is not affected by quantum computing.
    1) New algorithms for encryption : 
        * Algorithms like Kyber and Dilithium will become the new standard.
        
        
        
        
        



### Cookie : 
    1) Set by server
    2) Can be accessed by both browser and server.
    * HttpOnly : " httpOnly" cookie cannot be accessed from client like browser they can only be accessed by the server.
    * Normal cookie : Can be accessed using document.cookie().
    
### Local storage can be accessed by the browsers.


### Authorization header : To authorize the header.






### JWT : JSON web token
* Used to verify the users 



### Cookie : Mechanism to sent the data to the browser which is sent with each request.




### Setup for general authentication : 
    1) login Form
    2) enter email & password.
    3) make request 
    4) server gets email and password from req. (email must be unique) 
    5) checks user 
    6) if user doesn't exists sends back error message.
    7) if user exists checks for password.
    8) if password is correct generates token, sets expiry date and time.
    9) Sends back to in response.
    
    ### Making request: 
        1) Whenever user makes a request he does with include credentials.
        2) Server checks for credentials.
        3) if crendtial is absent redirect to login.
        4) if credential is present validate it.
        5) Find the user and it's details.
        6) Send the data according to the user.
        
    
    ### To sync frontend : 
        * We can make request to auth/api
        * request contains the session_id and using session_id it will fetch user detail and send back to response.
        * get the login details, user, role as a result.
        * can store in the context.
        * further can show hide some data based on content.

# Session detail : 
user_id	 session_id     	created_at	  expires_at	ip_address	   user_agent
42	    ae04c91d2f56aab3	2025-10-13	  2025-10-14	192.168.0.2	   Chrome/Linux
        
        
# Delete the session id after user logs out.

# It is always recommended to work httpOnly cookie. Because it cannot be accessed by js. also make it only go with secure over https.
# basic flags : 
HttpOnly; Secure; SameSite=Strict; Path=/; Max-Age=3600


// input form -> email/password -> backend --> validate against the data in the database -> if valid set cookie httponly.
// send cookie with every request.
// authrequest -> req(included cookie) -> using this req.cookie() we can find weather loggedin or not, if yes which user.



# If you want to get experience right ? 
* Do one thing ask to people who have worked in some sector they will share experience job karke hi milega aise jaruri nahi hai.
* and for top level experience you will have to spend near about 5-10 years which is not possible so its okay.
* Ask santosh data and other people while planing and doing all this stuff.

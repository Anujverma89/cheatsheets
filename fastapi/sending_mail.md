# Sending mail 

* **Flow**
    * Backend -> SMTP Server -> Client device
    * SMTP Server ( Gmail, outlook, Resend etc)


# SMTP server
    SMTP Server -> Backend client (node)
        |
        V
       UI client (gmail etc)

    gmail (UI) -> gmail backend (http server) -> Gmail smtp server -> Client


# flow : 
* Gmail acts as ui 
* Write mail it goes to backend sever using http 
* backend server trigger smtp server and send mail to client

* Nodemailer, Fastapi_mail all they talk to smtp server using SMTP
* Our UI talks to fastapi or node using http 

* SMTP server is must 
* Backend -> SMTP -> Client


* using http tools like `resend`
* Resend use http request to send data directly to client 
* backend -> http -> resend smtp -> client
# Fetch api : 
* Fetch api is a wonderful way to make request to the api to server.

# working : 
* Request object {-h, -d}
* Response object {-h -d}
* Request and response are the streams and once they are consumed they cannot be recreated.


# code : 
``` js

const url = "https://www.example.com/user/1"

fetch(url, 
{
method : "POST",
mode : "cors" | "same-origin" | "no-cors",
header : {
    
    "Content-Type" : "application/json",
    credentials : "include",
}
body:{

}
})

.then(response.json()) // this also returns promise
.then(console.log(data))

```


# Axios request : to include cookie in request  
* axios.get("https://api.example.com/data", { withCredentials: true });


# Content type : 
* application/json 
* text/plain 
* text/html
* application/x-www-form-urlencoded
* multipart/form-data
* application/xml or text/xml
* image/png , image/jpeg


## Accessing header : 
* Request.header;
* Response.header;

# Headers :{
    "Content-Type":"multipart/form-data"
}1


```js
    let header = new Header();
    header.append();
    header.get("Content-Type");
```

# web-driver: Web driver is different 
# Window : The main UI that we see and interact with.
# web- Worker : The backend process that we can run to perform heavy lifting without blocking the UI to run js in parallel.
# Service Worker : The process in between the client and server which is installed on the browser even when your site is not active and loading.
    * Service worker responds : To the push notifications 
    * Service worker helps : To build PWA
    * Service worker helps : To cache request.



# Cors concept : 



# Header : The information sent by browser and client on every request and response.
# Worker : 

# Privacy policy : we write what data will be collected, how that data will be used, whom we will share that data.
# Security Policy : How we secure your data so that third party cannot access to your data that is with us.


# Personal and private information : 
Postal address, email address, phone number, or other contact information
Passport number, bank account, credit card, social security number, or other official identifiers
Physical attributes such as height, gender expression, weight, hair color, or age
Health information such as medical history, allergies, or ongoing conditions
Usernames, when they can be linked to an individual
Hobbies, interests, or other personal preferences
Biometric data such as fingerprints or facial recognition data
* Medical data is private by law and some data is private by preference



# Tracking users : 
* Link decorating 
* Referer 
* Third party cookies 




# HTTPS : 
* Method : GET , PUT, POST, DELETE etc 
* Header : 
* Body (Payload) : 



# Service worker api : soon to work 





# Authentication is achieved 






























# what's left : 
1) Authentication and Authorization 
2) GraphQL 




# HTTP Header : 
* 
* 


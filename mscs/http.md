# HTTP : Hyper text transfer protocol.
* Http works on client server protocol 
* It is a backbone of communication over web.









### HTTP is stateless : 
* Statefull is achieved using : 
    * Cookie, 
    * Local storage, 
    * Session tokens, 
    * URL parameters.







* **Images & videos are stored at object storage in AWS or other object store.**
* **Their URL is stored in the browser.**












# Network transfer layers
___________________________________________________________________________________
Application layer : HTTP, SMTP, FTP (Message)
___________________________________________________________________________________
Transport layer : TCP, UDP (Segments, Datagram) = Message + source port + dest port 
______________________________________________________________________________________________________________________
Network Layer : IP (Packets) = (segments, Datagram) + source IP + destination Ip  (Destination ip is found using DNS) 
______________________________________________________________________________________________________________________
Data Link Layer : Mac address (frames) = packets + source mac address + destination mac address is found using ARP ( Address resolution protocol) 
_________________________________________________________________________________________________________________________________________________
Physical Layer : Wires and Cables (bits) = Now it is transferd from hop to hop  
__________________________________________________________________________________________________________________________________________________________











# Ports : 
* 80 http only 
* 443 https only






* Http is sent over tcp or TLS- encrypted tcp connection.
### TLS : Encrypted tcp connection (transport layer security) 







# Components of http : 
* Client : User agent, robots, browsers.
* Server : The web server which servers the response.
* proxies : Between server and client like cache, or gateway etc 






# Client : 
    * User-agents
    * Browsers 
    
    
    
    
    
# Servers : 
    * machines 
    * load balancers 
    * caches 
    * databases 
        * Clusters 
        * Shards 
        * CDNS 
        
        
        
        
        
# Headers : 
* **Set by proxy**
* X-Forwarded-For : ip1, ip2, ip3





# Getting clients IP 
* If directly web server no proxy : req.socket.remoteAddress;
* if proxy : X-Forwarded-For : ip1, ip2, ip3
* also with web server proxy : X-Real-IP





# Proxies : 
* Caching (the cache can be public or private, like the browser cache)
* Filtering (like an antivirus scan or parental controls)
* Load balancing (to allow multiple servers to serve different requests)
* Authentication (to control access to different resources)
* Logging (allowing the storage of historical information)






# HTTP is a state less but not session less.
* We can add cookies in the header's of http to make is session based.






# Features : 
* Authentication : WWW-Authenticate
* HTTP cookies 
* Caching 
* Sessions 






# Making request : 
* Fetch API ( Client to server) 
* XMLHttpRequest()
* Server-sent Events
    * Client can open the connection using EventSource.
    * Client can listen to the events which is stream.
    * Now server can create the events which client will listen and browser will parse it.






# HTTP Session : 
1) Connection Establishment ( TCP ) 
2) Request
3) Response 






# How data is sent between client and server over http ? 
**Request**
1) Headers : (information)  
2) body : "Content-Type" 
3) URL ( paramters, query)
4) Cookies : 
5) Method : (GET, POST, PUT, DELETE, HEAD, OPTIONS)
6) Form Data ( Special kind of body) 

**Response**
1) Status code 
2) Headers
3) cookies
4) body 
5) Redirect location 







### Maximum of times we sent data in body 
* if secure data use post 
* if file use POST & multipart/form-data
* if text-only and trivial use get



* **Data types we can send in body** They can be both send on get and post 
* application/json
* application/xml
* multipart/form-data 
* text/plain 
* application/x-www-form-urlencoded


# Data : 
* Text only enctype : application/x-www-form-urlencded ( Like key and value pairs for both ) or multipart/form-data
* Text + binary : multipart/form-data


# for GET : "Content-Type":"application/X-www-form-urlencoded" 
* req.query
* we can only sent a text data not the binary data

# for POST : both "application/x-www-form-urlencoded", "multipart/formdata"
* req.body
* we can ask both urlencoded and formdata bot 








# URL : Universal resource locator
* **Scheme** : scheme://username:password@host:port/path?query#fragments
* **Fragments** : Are handled by client itself.
1) https://www.gmail.com:80/something
 * Protocol 
 * path 
 * Domain 
 * parameter 
 * query 
 
 
* **query string** 
* https://www.tryweoo.com/search?q=value&sort=descending


```js
    // req.query for query

    app.get("/search",()=>{
        const que = req.query.q;
    }) 
```

* **path string**
* https://www.tryweoo.com/home



* **dynamic path**
* https://www.tryweoo.com/user/id


```js

    // req.params.id
    app.get("/users/:id",(req,res)=>{
        const id = req.params.id
    })
    
```






 
 
# Difference between body and form data
* form data is kind of body which can contain application/x-www-form-urlencoded or multipart/form-data
* body can be any kind of data like text, xml, json etc 






# Multipart/form-data : Because form is divided into multiple parts.
1) Each form field has it's content type and name and value 
2) Each field has a separating boundary.
3) for image "Content-Type" : image/png




# application/x-www-form-urlencoded : 
* Entire form is appended in a single string separated by & managed in key & value pairs.






# Limit of get request URL 2048 character.
* It is not inforced by the http but by the browser. 






# HTTP messages : 
* Request : Send by client to trigger action on server
* Response : Answer sent by server to request.
* everything like body, header, status, etc makes a message






# Compression : 







# Headers : 
* Headers are case insensitive. 
* "Content-Type" : says what kind of data is being sent by browser and server.
* "Location" : in response header says where to go next , which location to navigate next.
* "Authorization" : Authentication token 
* "cookie" : cookies are different for different paths and locations.
* "HOST" header : Says where we are making request.


* Entity Headers (Both)
    Content-Type - Media type of the body
    Content-Length - Size of body in bytes
    Content-Encoding - Applied encodings (gzip, etc.)
    Content-Language - Language of content
    Last-Modified - Last modification date
    ETag - Entity tag for caching
    Content-Disposition : name : 

* General Headers (Both)
    Date - Message timestamp
    Connection - Connection options (keep-alive, close)
    Cache-Control - Caching directives
    Transfer-Encoding - Transfer encodings applied
    
    

* Request header
```js
    headers:{
        Authorization : Bearer sauihfasiurhisufhasksjfhaus
        cookie : sessionID=abc123; user= 12;
        Host - Target server (required in HTTP/1.1)
        User-Agent - Client software information
        Accept - Acceptable response media types
        Accept-Language - Preferred languages
        Accept-Encoding - Acceptable encodings (gzip, etc.)
        Authorization - Authentication credentials
        Cookie - Stored cookies for the domain
        Content-Type : multipart/form-data
        Content-Disposition : form-data; name="profile" filename = "photo.png"
    }
```



* Response header
```js
    headers:{
        set-cookie : sessionId=xyz789; HttpOnly; Secure; Path=/
        Date: Wed, 23 Sep 2025 12:00:00 GMT
        Server: nginx/1.18.0
        Content-Type: application/json; charset=utf-8
        Content-Length: 256
        Content-Encoding: gzip
        Cache-Control: public, max-age=3600
        ETag: "abc123def456"
        Last-Modified: Wed, 23 Sep 2025 11:30:00 GMT
        Set-Cookie: sessionId=xyz789; HttpOnly; Secure; Path=/
        Access-Control-Allow-Origin: *
        Location: https://api.example.com/users/123
        Content-Type : application/octet-stream
        Content-Disposition : attachment(for download) ; inline (for rendering in browser); filename="report.pdf";  
    }
```





# Media type : also know as MIME type ( Multipurpose Internet Mail Extension) 
* format : Type/subtype eg. text/plain 
* there should not be the 





* **application/octet-stream**
* This tell the browser that the file should be prompted for download in the response.
* this is raw and generic binary file that should be downloaded.





* **Developer types**
* text/css
* text/javascript
* text/plain
* text/html
* application/octet-stream (for download) 
* application/json
* application/x-www-form-urlencoded
* multipart/form-data
* multipart/byteranges : for partial response.
* application/pdf
* application/zip 

* type are important in the response and the request both. if types are not defined browser or server tries to infer it. 
* Sometimes browser infers correctly, sometimes it fails.





# HTTP authentication 
* Authentication is used to verify the user against the details provided by himself.
* Flow : 
    * -> Request.
        * -> Unauthorized.  
            * -> Authorization token request.
                * -> validate.
                    * -> validation successful. 
                        * -> Send results.





# HTTP caching 







# HTTP cookies : 







# Range request : 



















### Status code : 

1xx - Informational

100 Continue - Client should continue with request
101 Switching Protocols - Server switching protocols
102 Processing - Server processing request (WebDAV)

2xx - Success

200 OK - Request successful
201 Created - Resource created successfully
202 Accepted - Request accepted for processing
204 No Content - Success but no content to return
206 Partial Content - Partial content delivered (range requests)

3xx - Redirection

301 Moved Permanently - Resource permanently moved
302 Found - Resource temporarily moved
304 Not Modified - Resource not modified since last request
307 Temporary Redirect - Temporary redirect (preserve method)
308 Permanent Redirect - Permanent redirect (preserve method)

4xx - Client Error

400 Bad Request - Invalid request syntax
401 Unauthorized - Authentication required
403 Forbidden - Server refuses to authorize
404 Not Found - Resource not found
405 Method Not Allowed - HTTP method not supported
409 Conflict - Request conflicts with server state
422 Unprocessable Entity - Valid syntax but semantic errors
429 Too Many Requests - Rate limiting

5xx - Server Error

500 Internal Server Error - Generic server error
501 Not Implemented - Method not implemented
502 Bad Gateway - Invalid response from upstream
503 Service Unavailable - Server temporarily unavailable
504 Gateway Timeout - Upstream server timeout




// Route : where user hits (Api) /user , /home, /profile?name=Anuj
// in graphql there is single route /apis/graphql
// in django they are url 

// controller : where business logic are written 
// in graphql they are resolver 
// in django they are views

// models : where database tables are defined.
// in django and graphql they are models


// view : What we see in frontend
// in django they are template 


// middlewares : which are operated between route and contoller



# flow : 
    url request -> path match -> validator -> Middleware -> controller 
    

eg : 
    app.get("/editprofile", middleware, profilereditor) 
    


# middleware operator
middleware((req,res,next)){
    if(req.user == user.profiel) {
        next()
    }
    else{
        return noneditableprofile
    }
}


# end controller 
profileditor((req,res)){
    perform anything you like over here
}


# in next.js 
* route.js -> API 
    * exports HTTP METHODS
* page.tsx or page.jsx -> Frontend route 
    * exports function and jsx 
    
    

# GraphQL : 
* HTTP end points exits like normal http end points.
* When the browser hits at this end point that is api/graphql ( the graphql server defined over here handles the request.
* app.POST("api/graphql", createHandler({
    schema: schema,
    rootValue: root,
  }),)
    
* browser will git : 
    fetch("https://www.something.com/api/graphql",{});

* After this graphql handles everything.
* Parses Abstract syntax tree.
* Matches the document with schema.
* then calls the realted resolver.



# Graphql : 
* Querys are always gives response. 
* response is either data or error.
* Doesn't handles status codes and other stuffs.
* We have to manually apply the validators and middlewares before going to that endpoint.


# AS-Integrations : 
    * Apollo Server GraphQL Integrations.
    * This package provides the integration api of graphqlQL server to other frameworks.
    eg : follows from Top to Bottom or Bottom to Top.
        1) Graphql server 
                |
        2) Integration
                |
        3) Framework level http methods 
        
        
        
    

# Data transfer over internet : 
    1) Data transfer over internet is usually done as JSON or XML.
    2) Serialize : Convert Object into String. 
    3) De-serialize : Convert String into Object.

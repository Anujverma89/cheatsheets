#) Web hosting : 
    * A Records: Map the domain name to an IPv4 address.
    * AAAA Records: Map the domain name to an IPv6 address.
    * MX Records: Specify mail servers for a domain.
    * CNAME Records: Create an alias for a domain.
    * DNS : Domain name system. A system to find IP corresponding to domain.
    * Nameservers : A a actual physical server that actually holds the IP's corresponding to domain name.
    
#) Information security : 
    * **SSL**
    * **TLS**
    * **Encryption**
    * **Decryption**
    * **CSRF**
    * **JWT**
    * **Session Management**
    * **SQL Injection**
    
    
#) CSRF 



#) CORS 
* Cors is implemented by browser.
* It only allows the request in same origin.
* There are three modes : "cors", "no-cors", "same-origin"
* type of cors request : 
    * Simple(makes direct request)  , Preflight ( for complex request first checks the origin then makes request) 
    
* The server has to set which all origins are allowed to request :

```js
    // to set and allow cors 
    Access-control-allow-origin = "https://www.tryweoo.com"
    Access-Control-Allow-Credentials: true
    Access-Control-Allow-Methods: GET, POST
    Access-Control-Allow-Headers: Content-Type, Authorization
```


* the client has to sent : 
    fetch(url, {
        headers:{
            Content-Type : "Application/json"
            Credentials : "include",
        }
        mode : "cors"
    }
###  if the cors is set to no-cors :
    * Request is sent to the server, but the response is not allowed to be parsed and accessed by javascript for security mechanism.
    
    
    
    

#) Wrappers (help frontend connect with backend) to make http request 
* Fetch 
* Axios
* XMLHttpRequest()

# Techniques to design API's for backend (Application programming Interface) 
* Rest
* GraphQL 

#) Flow 
* Web : 1) React, Next, PostgreSQL, CSS, Tailwind, TS, Webpack, Turbopack, babble
* Deployment : AWS
* Communication : HTTP over internet(TCP-IP) 
    * HTTP : Application 
    * TCP/UDP : Transport 
    * IP : NEtowrk 
    * Ethernet : Data link layer 
    * Cables, fiber optics : Physical layer 
* Secure communication : SSL, TLS 
    

# Working of the webpage : 
* SSL TCP handshake is done at 443
* with SSL TCP Handshake is done at 80
* User types url on browser
* Browser finds the the ip address corresponding to url using DNS 
* Browser makes TCP connection with server using IP 
* SYN(by client), SYN-ACK(by server) , ACK(by client)
* then SSL, TLS handshake is done
* Then server sends the encrypted response
* Client decodes it 
* Browser renders it.



# Authentication : 
* validate if the user is valid 
* How ? 
* First when creation the password and email will be stored 
* after it is created one can login.
* while login we will access the input and check detail.
* if valid we will send email for MFA 
* After MFA if valid generate token and send it with cookie 
* Again when user makes request we will attach the token and check if the cookie is valid and not expired
* IF valid we will check what we want to do .




# Graphql 
* api end pint 
* schema 
* resolver 
* Data source 

# Flow : 
--> Hit API ("api/graphql") with operations defined on it.
    --> parse the body 
        --> checks for query 
            --> checks for the resolver 
                --> resolvers checks for schema 
                    --> valid schema return result. 
                    
                    
                    
# schema
# type User {}
# type query{
    getUser:User!
}
# type Mutation{}
# type subscription{}

```js
    export const resovler = {
        getUser:()=>{
            return db.User.find();
        }
    }
```


```js
    # client
    query = `getUser{
        name,
        email,
        pass
    }`
    
    fetch(url,{
        method:"POST",
        mode : "CORS",
        body:{json.Stringify({query:query})}
    })
    
```



```
    const function graphql(POST, req, res){
        const query = req.body;
        const server = new ApolloServer(schema, resoler);
        data = server.handle(query)
        res.json(data);
    }
```


# Resolver : 
* Resolver  ---  connects to dataSource & API
* field in the type query are entry point to our schema.
* Listing! : "Something cannot be null"


getUser(_,__,ctx,)=>{

}

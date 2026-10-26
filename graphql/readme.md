   
# graphql : 
* schema : 
    1) fields available 
        type Suggestion{
        
        }
        
    2) root operations : 
        type query{
            getSuggestions:[Suggestion]!
        }
        
        type mutation{
            markAsRead:[Suggestion]!
        }
        
        
    3) Resolver 
    
        export resolver = {
            query:{
                getSuggestions: ()=>{
                
                }
            }
            
            mutation:{
                markAsRead:(parent,arg,context,info)=>{
                    
                }
            }
        }
        
        
* Writing document  
```js
    // here the gestSuggestion should match the operations in schema
   const getSuggestionsQuery = `
   getSuggestion{
   
   }
   ` 
    {
        "data":{
            "queryname":{
                    id:13,
                    name:"Anuj",
                }
            }
        "error":{
            "ifError":{
                id:1,
                eror:"something went wrong",
            }
        }
    }

    // if we don't specify the operation type in query the default is query eg
    {
        getSuggestion{
        
        }
    }
```
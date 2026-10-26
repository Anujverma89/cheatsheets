const server = apolloServer({
    typeDefs:typedefs,
    resolver:resolver,
})

// this is the schema that we have designed
const userSchema = `
    type User{
        name:String!,
        email:String!,
    }
`

const suggestionSchema = `
    type suggestionSchema{
        name:String!,
        email:String!,
    }
`
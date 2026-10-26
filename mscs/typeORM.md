# ORM : 
* typeorm : nest / next
* ORMs are build by third party software vendors to enhance the functionality.
* ORM is helpful to reduce the pain of writing the huge maintainable SQL.
* We write the native code and ORM converts that code into SQL.



* Orms can help you work with database in three main ways: 
* 1) ORM Class & Methods 
* 2) Query Builder 
* 3) Raw SQL 



###  Typeorm : 
* Benefits of using ORM : 
    * We don't have to write SQL manually.
    * We have the extra security of SQL injection.


* pnpm install typeorm, reflect-metadata, @type/node
* reflect-metadata : this is used to define the type of data in the column.
* typeorm : main library for working typeorm


* @entity() : class decorated with entity is a model(), we can perform following operations on load/insert/update/remove and other operations.
* @column() : used to convert property into column. we can define the type of column in column()
* @primaryColumn() : used to define primary key
* @primaryGeneratedColumn("uuid") : used to generate primary id 
* @column({unique:true});
* Datasource is basically the connection and the source of the database.
* Entity Manager : Is a interface to interact with database it gives us methods like find(), save(), findOne(), delete() etc which we can apply directly on tables.
    * tableName.manager.save(data_object)
* Repository : It is also an interface to interact with table remember ( single table not entire database ).
    * const userRepository = dataSource.getRepository(table_name); // this is the new repository you can use with given table.








# Relations


* Relations using foreign key: 
    * One to One 
    * One to Many
    * Many to One
    * Many to Many ( Creating different table)
    * Relations can be Uni-directional Relation is written only on one side of the relation or Bi-directional relation is written on both side of the table.
    
* @ManyToMany({eager:true}) // we don't have user relation to fetch the relation.
* @OneToMany()
* @ManyToOne()
* @OneToOne()
* @JoinColumn()
    * Join column is mostly used in owning column which owns the relationship i.e. which holds the foreign key.
* @JoinTable()
* @cascade, @eager, @onDelete("cascade"), nullable:true


* ManyToMany({
    eager:boolean (default : false),
    nullable:boolean (default:true),
    cascade: cascade: boolean | ("insert" | "update" | "remove" | "soft-delete" | "recover")[] (default: false) ,
    onDelete: "RESTRICT"|"CASCADE"|"SET NULL" default "RESTRICT",
    orphanedRowAction: "nullify" | "delete" | "soft-delete" | "disable" (default: disable),
    
})

* OneToOne({()=>AssicoiatedTable, eager:true}) // don't have to user {realtion=[]} to find all the data
    JoinColumn()
    columnName:type
        : JoinColumn() is only to be used with OneToOne() relations in the table where we have to define the foreign key like 
        
        * On photos table: 
            * ManyToOne(()=>User, (user) => user.photos)
            JoinColumn() // creates column user_id foreking key in photos table
            
        * On user table :  
            OneToMany(()=>Photos, (photo)=>photo.user)
            photo:Photos[]
            
            
### @JoinColumn() is automatically created on OneToMany() on many side.
### We user @JoinTable() in ManyToMany() relation
### In relation when the parent row is deleted we can perfrom actions like : 
    1) cascade( delete the child rows) 
    2) nullify (set the foreign key in child as null it doesn't point anywhere) 
    3) Restrict || NO ACTION ( don't allow parent to be deleted) first delete the child
        

* OneToMany(()=>Photos, (photo)=> photo.user,{
        eager:true, // loads the realtion automatically without putting the realtion{RelationName:true}
        cascade:true,
        onDelete:"SET NULL",
        nullable: true, // can the child relation be null 
        orphanedRowAction : "delete"
    })
    photo:Photos[]


* @JoinColumn() --> Creates the foreign key.
    * It must be set only on oneside.
    
    
* bidirectional 
* In directional relationship we assign this table relates to which field of related table and that table relates to which field of this table.
* eg: 
    Table A : in table A we link table b and which field of table belong refrenses to this
    class A{
        // b table
        @OneToOne(()=>B, (b)=>b.a_name) // which field in b table 
        b_name:B
    }
    Table B
    class B{
        @OneToOne(()=>A, (a)=>a.b_name))
        a_name:A
    }
    
    

```js
    export class User{
        
        @OneToOne(()=>Profile, (profile)=>profile.user)
        profile:Profile
    }
    
    
    export class Profile{
    
        @OneToOne(()=>, (user)=>user.profile)
        @JoinColumn()
        user:User
    }
```

* **Inverse Relation**
    * In inverse relation we can fetch data from both sides like 
```ts
    export class User{
        @PrimaryGeneratedColumn()
        id:number;
        
        @Column()
        name:string;
        
        @OneToMany(()=>Post)
        post:Post[]   
    }
    
    export class Photo{
        @PrimaryGeneratedColumn("increment")
        id:number
        
        @Column()
        url:string
        
        @ManyToOne(()=>Post, (post)=>post.photo)
        post:Post
        
        @ManyToOne(()=>User)
        user:User[]
    }
    
    
    export class Post{
        @PrimaryGeneratedColumn("increment")
        id:number;
        
        @Column({type:"varchar"})
        caption:string
        
        @OneToMany(()=>Photo, (photo)= photo.post)
        photo:Photo[]
        
        @ManyToOne(()=>User)
        user:user
    
    }
    

```


// realtionship : 
/**
 * 
 * class user{
 *  @PrimaryGeneratedColumn("increment")
 *  id:number;
 * 
 *  @Column({type:"varchar",length:100});
 *  name:string;
 * 
 *  @Column({type:"varchar",length:10})
 *  mobile:string;
 * 
 * }
 * 
 * 
 * 
 * 
 * 
 * class Post{
 * 
 *  @PrimaryGeneratedColumn("increment")
 *  id:number
 *  
 *  @Column({type:"varchar",length:"200"})
 *  caption:string
 * 
 *  @OneToMany((photo)=>Photos,(photo)=>photo.post)
 *  photos:Photos[]
 * 
 * }
 * 
 * 
 * class Photos{
 *  @PrimaryGeneratedColumn("increment")
 *  id:number
 * 
 * 
 *  @Column({type:"varchar",length:"100"})
 *  url:string
 * 
 *  @ManyToOne(()=>Post,(Post)=>Post.photo)
 *  post:Post
 *  }
 * 
 * const post = new Post();
 * post.caption = "Feels amazing to be with you and get in touch";
 * 
 * 
 * 
 */
 
 
 * Data can be fetched using : 
    * Query builder.
    * direct fetch 
    * const userRepo = datasource.getUserRepository(User)
            userRepo.find({
                relations:{
                    realtion:true;
                }
            })

export class Photos{
    ManyToOne(()=>User,(user)=>user.photos)
    @JoinColumn()
    user:User

}

export class User{

    
    // single user can have miltiple photos
    @OneToMany(()=>Photos,(photos)=>Photos.user)
    photos:Photos[] // array of photos
}






# Schema : 
* schema is a logical definition  of a database.


# Data source :

* The place from which the data is fetched or put into.
* We have to define the source and export it so that we can use it later.
* We can create One or more dataSource in same application.
* Data source gives us a connection to database.
* Inorder to configure data source we pass some options in data Source and options depend on different database type .


* **DatasourceOptions**
{
    type:"",
    name:"",
    port:"",
    database:"",
    username:"",
    password:"",
    entity:[],
    synchronize:true, // don't use in production 
    subscribers:"",
    migrations:"",
    logging:"",
    logger:"",
    poolSize:"" //no of connections
    dropSchema:"" //don't use in production 
    migrationsTableName:"name of table which will hold migration"
    cache:"to cache the query result"
    entitySchema:""
}

* entitySchema : this is also an approach to design a entity in javascript or table in database incase when there is no support for decorators.
* You can use any from entitySchema or entity.


* Subscriber : Subscriber are the classes which helps to listen to certain events in the database like read, update, delete etc.
* Schema : Schema is a name space in the database where which can have multiple tables. 
            * Schema helps to logically seperate the databases into different parts with in database with some similarity.
            * Schema is namespace that groups multiple tables within database logically
            
* **Tree Repository** : TreeRepository is a specialized repository used for tree-like or hierarchical data structures, where entities are related to themselves — i.e., parent–child relationships.
            

* **Steps**
    * create datasource : 
    * we need to 
    ```js
        const datasource = new DataSource({
            type:"",
            host:"",
            port:"",
            username:"",
            password:"",
            entity:[],
            sync:true,
            // always use a throw  to throw an error and catch it
            invalidWhereValuesBehaviour:{
                null: "ignore" | "sql-null" | "throw",
                undefined: "ignore", | "thorw"
            }
        })
        export datasource;
        
        // after creating datasource we can export it 
        // to work with datasource we have repository or manager
        
        //1) manger helps to work with all 
            datasource.manager.save()
            datasource.manager.find()
        
        //2) Repository helps to work with one table
        const userRepo = dataSource.getRepository(User);
        
        
    ```
    
# Using replica of database for optimization 

```js
    const ds = new DataSource({
     type:""
        username:""
        password:""
        port:"",
        replication:{
            // All the read queries will go to master itself. You have to manually put the slave in our query.
            // datasource.createQueryRunner("slave") // uses slaves aginst query.
            // datasource.createQueryRunner("master") //uses master aginst query.
            
            defaultMode: "master",
            master: {
                host: "server1",
                port: 3306,
                username: "test",
                password: "test",
                database: "test",
            },
            slaves: [
                {
                    host: "server2",
                    port: 3306,
                    username: "test",
                    password: "test",
                    database: "test",
                },
                {
                    host: "server3",
                    port: 3306,
                    username: "test",
                    password: "test",
                    database: "test",
                },
            }
    })

```

* **Master** is used for write but can be overridden.
* **Slaves** ares used for query but can be overridden.
* There can be only one master and multiple slaves in general master replication.
* There can be multiple masters in multi-master replication.



# Using multiple databases in same dataSource
```
    const datasource1 = new DataSource({
        type:""
        username:""
        password:""
        port:""
        database:"defaultDatbase"
    })
    
    // while using multiple databases in same datasource we have to provide the database name in enity decoratro and that entity will belong to that database.
    @entity({database:"anotherdatabase", schema:"schemaname you want that this table should belong to "})
    class Photo{
    
    }
    

```



# Using multiple data Sources
```js
     const datasource1 = new DataSource({
        type:""
        username:""
        password:""
        port:""
    })
    
    const datasource2 = new DataSource({
        type:"",
        username:"",
        password:"",
        port:"",
    })
```


# apis : 
* datasource.manager.find({
    where:IsNull() // this says that the data we want the data with NULL value
    })
* datasource.mongoManager.find()
* datasource.getMetaData(User)
* datasource.hasMetaData(User)
* datasource.isInitialized()
* datasource.runMigrations()
* datasource.destroy()
* ds.dropDatabase()
* ds.getRepository()
* ds.getMongoRepository()
* ds.query("select * from User") // run raw sql query
* ds.transaction("") // run multiple datbase
* ds.createQueryRunner("") //

# This is api chaining
const users = await dataSource
.createQueryBuilder()
.select()
.from(User, "user")
.where("user.name = :name", { name: "John" })
.getMany()


# In typeorm when the value is null or undefined in the where conditions it returns all the values in the database. we can define the mechanism to prevent this because this is security leak.
* if null we can throw error, 
* we can ignore 
* we can consider it as a SQL-NULL
* if we want to fetch something where something is null we can use where text : IsNULL() // tells that text is null.






# Entity : 

* A table in the database,
* Must have primary column
* Can have other columns as well.
* @Column()
* @PrimaryColumn()
* @PrimaryGeneratedColumn()
* @CreateDateColumn()
* @UpdateDateColumn()
* @DelteDateColumn()
* @VersionColumn()

* **We can also have vector columns**
* @Column("vector")


```js
    @Column({type:"varchar"})
    @Column("varchar")
    
    @Column({type:"enum"
        enum:enumName,
        default:enum.propetry
    })

```


# Column options : 
@Column({
    type: "varchar",
    length: 150,
    unique: true,
    nullable:true,
})
name!:string


# Ways to reduce duplicates.
#### We can also perform entity Heritance.
class A{

}

class B extends A{

}

class C extends A{


}
#### table embedment over inheritance is also a way to reduce duplication
class Name{
    @Column("varchar")
    Firstname
   
    @Column("varchar")
    Lastname
}


class student {
    // this is called embedment
    @Column(()=>Name)
    name!:Name

}

#### Tree entities
* where we have a hierarchical  database we can use Tree entities to work with database.
* We have a treeManager(), treeRepository() etc


#### Views entities 
* View in database is a virtual table that is created on basis of a query.
* View entity maps to that virtual table of a query.
* It is used to avoid writing complex queries.
* View entity defines the query and the table that will map to that query after execution in same viewEntity() definition.
* This helps to establish a code re-usability. 
* we can use both query builder or simple query in expression in view entity.


@ViewEntity({
    expression : `select * from post right join user on post.user_id = user.user_id`
})
export class PostView{
    @ViewColumn()
    column_name_in_view;

}

// note the postView should have all the columns in that are to be fetched using expression and store it in the result

____________________________________________________________________________________________________


# Entity Manager : 
* with entity manager we can manager all the entities at a place using manager for operations like insert, update, delete , search etc
* datasource.manager.find()
* datasource.manager.save()
* datasource.manager.findOneBy(User,{
    where:{
    id:1
    }
})


# Repository : 
* Repository is also a manger but just for one entity .
* const userRepository = dataSource.getRepository(User);
* userRepository.save();


# Find by : 
userRepository.find({
        select: {
            firstName: true,
            lastName: true,
        },
        relations: {
            profile: true,
            photos: true,
            videos: true,
        },
        where: {
            firstName: "Timber",
            lastName: "Saw",
        profile: {
            userName: "tshaw",
            },
        },
        order: {
            name: "ASC",
            id: "DESC",
        },
        skip: 5,
        take: 10,
        cache: true,
})

#### Builtin operators for more operations : 
```js
    In, Not, IsNull, LessThan, MoreThan, Equal, MoreThanOrEqual, LessThanOrEqual, Like, ILike, Between,Any, ArrayContains , ArrayContained, ArrayOverlap, Or
```

#### We can also create Custom Repositories.

#### Entity Manager API's
* .dataSource
* .queryRunner
* .transaction
* .query
* .sql
* .createQueryBuilder
* .hasId
* .getId
* .create
* .merge
* .preload
* .save
* .remove
* .insert
* .update() // specially when to update
* .updateAll
* .upsert
* .getId
* .hasID
* .preload(databaseUser, newObject) // replaces databaseUser empty values with data from newObject.
* .save() //saves or modifies new
* .remove([]) // rmeove one or array
* .insert() // inserts the new one specially when to insert
* .upsert() // if already exists modify it and if not insert it , we can use save for same utility upsert() is more efficient
* .increment()
* .decrement()
* .exists() // checks if the entity exits in the database.
* .existsBy()
* .conut()
* .countBy()
* .find()
* .findBy()
* .findAndCount()
* .findAndCountBy()
* .findOne()
* .findOneBy()
* .fineOneOrFail()
* .clear() // truncates the table
* .getRepository()
* .getTreeRepository()
* .getMongoRepository()
* .release()




#### Repository apis : 
* softDelete(id) // marks column as delted 
    // only works with @DeleteDataColumn()
* delete() // directly deletes data on database 
    // no tirggers 
* remove () // first loads the data in memory and then deletes
    // perform triggers like beforeDlete and afterDelete
* clear() // truncates the table 
* restore() // restores the data which is soft delete 
* sum() 
* average()
* minimum() 
* maximum() 




// skip and take is used for pagination 
offset and limit : 
offset : where it should start from. 
limit : how many rows after offset.
current_page = 0 ;
pagesize = 10 
offest = current_page * pagesize;  = 0 
limit = page_size


 
 
 
# Seeding : 
    Setting up initial data 
    * Like we atleast need one admin user to perform action which can be done using seeds and factory generator.
    * That user can create and assign the roles.
    
    
    
    
    
# Migration : 
    * Modifying the existing tables and relations to adopt new changes.
    * Migration is a file that contains the sql query 
    * There are four main commands : 
        1) npx typeorm migration:create --name src/migrations/addedsomething (creates migration without query in it) 
            * provides us additional support for customisation.
        2) npx typeorm migration:generate --name src/migration/addsomething --datasource /src/models/data-source.ts (generates migration file along with the query in it
        3) npx typeorm migration:run
        4) npx typeorm migration:revert 

    * Flow : 
        1) Create enity 
        2) add enitity in datasource 
        3) add migration file in datasource 
        4) run migrations
    
    * You should always check the migration file before running the migration and you have to modify the migration file manually.
    * Migration is a file where we write SQL queries and run them when needed.
    
    * pnpm typerom migration:create <path-to-migration-file> // creates a simple migration.ts file 
        * We have to write sql query manually over here. 
        * up method is used for upgrading the db schema and make changes.
        * down method is used to rollback to previous schema down method is used to revert that change made in up.
    
    * pnpm typeorm migration:generate <path-to-migration-file> // generates a migration file along with query in it.
        * we can modify the query as per need.
        
    * pnpm typeorm migration:run <path-to-migration-file> // to re implement the change in the database.
    
    * pnpm typeorm migration:revert <path-to-migration-file> // to revert the changes 
    
    * pnpm migration:run, migration:revert only takes .js files inorder to run ts file we have use use typeorm-ts-node-esm, typeorm-ts-node-commonjs
    
    * INstall typerom CLI : 
        * npm i -g typeorm
        
    * use this below command to run migrations : 
    npx ts-node -r tsconfig-paths/register ./node_modules/typeorm/cli.js migration:run -d src/lib/dataSource.ts
    
    
    
    * **Flow**
    1) Create entities 
    2) Either use synchronization : true
    3) Create migration and write sql manually : typeorm migration:create path-and-file-name-of-migration
    4) generate migration to get sql automatic : typeorm migration:generate path-and-file-name-of-migration -d path-to-data-source
    5) add the generated migration path to migration in datasource 
    6) run the migration passing the datasource file to help connect with db and run migrations.
    7) typeorm migration:run -d path-to-dataSource
    
    
    
    
    * **working with ts & typeorm**
    1) typeorm uses js runtime that is node to convert the models into db.
    2) You can also compile js file directly from typeorm node.
    3) If your files are written in typescript you can convert them into JS. 
    4) Use ts-node to work with typescript files directly.
    
    * **ts-node**
        * ts-node is a repl like node for typescript files.
        * we can use : typeorm-ts-node-commonjs migration:create, run, generate, revert(for common js module)
        * we can use : typeorm-ts-node-esm migration:create, run, generate, revert (for ES modules) 
    
    * **tsconfig-paths**
        * for path matching or resolution of paths.
    
# Transaction 
* A transaction in SQL is a sequence of one or more SQL operations (queries) that are executed as a single unit of work.
* suppose if we want a payment app features if money is deducted it must be credited to someones account else it should be refunded we can do this using transaction. these both will be added in transaction and if fails we will roll back.



# Query builder : 
* Way to write  a complex query specially which is difficult with pure ORM.
* We can run sql query without actually writing SQL query with the help of query builder.



# Query Runner : 
* Used when we want to work with transactions.
* For persistent connection.
* For managing commit and rollback manually.
* For managing transactions.
* datasource.queryRunner();


# Summary : 
    * Crate datasource (one multiple etc) 
        * export datasource 
            * Initialize datasource 
                * use that datasource 
                    * perform actions like insert, update, delete, put, patch etc 
                        * close connection
                        
                        * Main mode of operations : 
                            1) Raw sql 
                            2) Query Builder 
                            3) ORM 
                            4) query 
                            
                        * Operations using : 
                            1) queryRunner()
                            2) manager() 
                            3) repository()
                            
                        
                        * special columns 
                            1) DeleteTimeColumn()
                            2) * @CreateDateColumn()
                                * @UpdateDateColumn()
                                * @DelteDateColumn()
                                * @VersionColumn()
                            3) 
                            4) 
                            
                        * Apis : 
                            1) manager()
                            2) repository()
                            3) 
                            


# typeorm CLI ( command line interface )
* Modules type in node : 
    1) ESM ( ecmascript) (export default mod1 , export names, import "something").
    2) Commonjs ( module.exports = {mod1, mod2}, require("mod1")) 
    
    * By default node uses commonjs.
    * Inorder to make node use esm module.
        * set type = "module" 
        * or set extension as .mjs
    
    
    * Compiling typescript file into js file : 
    * **npx tsc datasource.ts** generates corresponding JS file.
    
    
    
    * if you are using javscript nothing to worry about : 
        1) simply use typeorm migration:generate location -d datasource 
        
        
    * if you are using typescript you have to user a tsnode version with your package type : 
        1) if you are using a es module typically next.js or modern frontend system you basically 
            1) add type in package.json : "type" : "module"
            2) next install typescript version of node becuase typeorm uses node : npm install ts-node
            3) now use typeorm-ts-node-esm for es module 
            4) typeorm-ts-node-commonjs for commonjs module
        2) Don't use circular imports and all
        
        
    * don't use dynamic import it will cause error in node environment while using typerom 
    * migration : ["src/migration/*.ts"] // this will give error 
    * migration : [MigrationName] // this is nice one.

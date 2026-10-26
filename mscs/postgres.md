# PostgreSQL : Is a object relational database management system (ORDBMS) 
* It is free of cost and can be modified, distributed and used for any purpose.
Fast performing, free and OpenSource database 

# History : 
    * POSTGRES(1986) -> Barkely postgres project 
    * postgres95 -> added SQL in POSTGRES
    * postgreSQL officially named

# Architecture : 
    * Client (any clinet like webapp, mobileapp)
    * Server (postgres)


# Installation and configuration 
* Install it using apt command becuase it is available opensource
    * sudo apt install postgresql
* Running, stoping and checking as service 
    * systemctl status postgresql
    * systemctl stop postgresql
    * systemctl restart postgresql
    * systemctl start postgresql
* we can install from binary because they are precompiled.
* we can also build from source code as wll

    
# Peer login : 
* Peer authentication method : 
* It is used by Postgres to validate the user against the postgres user.
* Lets take an example 
* The user of os is anuj and is currently switched to anuj account 
* now when we run psql (It checks if the current os user is available in postgres)
* If yes then it allows to login else rejects.
* We cannot use password and username for login in peer login unless we modify the configuration.

    
    


# Authentication setup 
current password : ( user : root ) ( password : aahar)
* Login using user and password : psql -U root -W 
* password
* sudo -u postgres psql (Using superuser login user) and no password
* postgres uses a peer authentication method by default 
* postgres is a super user 



# Commands and syntax 
```JS
    $ -> stands for shell
    => stand for sql 
```
$createdb databasename$



# Running on terminal 


# psql  ( PostgreSQL Interactive terminal)
* psql is a postgresql shell which is used to interact with postgres server 
* psql command tries to connect with postgres server 
* it requires user and password for the same purpose
* psql doesnot required password unless we don't modify the configuration file and the peer is set to md5
* we can modify this file `sudo nano /etc/postgresql/*/main/pg_hba.conf` to change the method of authentication from peer to password


# Configuration & Setup : 
* A database cluster is a collection of databases that is managed by a single instance of a running database server



# password and user 
* ubntai - user 
* ubntaihome - pass
* you have to grant permission to user for doing different stuff


# MongoDB with django ( Note mongo by default only works with Relational database)
* Connecting MongoDB with Django can be done using few libraries : 
    * PyMongo (Most prefered one for working, it's also standard one)
    * Djongo (used when migrating from sql to mongodb so don't have to change schema)
    * MongoEngine (Object Document Mapper, Provides Declarative API ) 
    * The way to use mongodb in django is similar to other frameworks like node and all

* Terminology : 
    * Database : Database
    * Collection : table 
    * Document : Rows 
    * field : columns 
    
    
# Inorder to send mail from django 
* Django uses django mailer 
* we have use all our cerdentials 
* Inorder to use the google account we have to use smtp server and we have to turn on 2FA as well.
* We have to generate application specific password and use it

# "I was born alone, I'm a alone. Nothing else." I have to give not except.




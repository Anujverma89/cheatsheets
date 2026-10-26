# Installation : 
* `From binary package` : install from the binary package available on the internet 
* `Build from source code` : Build the system from the source code, recommended for those who wants to develop postgres or extension.
* `From pre available directories` : Snap store, apt repository like `sudo apt install postgresql`

# Setup & Operation : 
* postgreSQL : When you install a postgres db from package, it auto creates an user postgres.


# Setting a data directory : 
* You can setup data directory for a server where data will be stored. 


# there are several ways of authentication in postgres few discussed here are : 
* peer authentication : OS and db has same user 
* password auth : role and password 



# Setting up a SSL and turning on a default ssl use mode.

# Roles : 
> **Roles** : Roles help in access management of the resource.

> **CREATE ROLE**
* CREATE ROLE role_name ATTRIBUTES;  
* **ATTRIBUTES** : LOGIN, BYPASSRLS, SUPERUSER, CONNECT, INHERIT, REPLICATION, CREATEDB, CREATEROLES 

> **DELETE ROLE**
* You cannot delete a role unless it owns something. 
* First take the ownership of everything from role you want to delete 
* REASSIGN OWNED BY current_role TO new_role;
* DROP ROLE current_role;
* If you want to delete along with resource : `DROP OWNED BY current_user`

> **TRANSERFER OWNERSHIP**
* ALTER ROLE TABLE existingowner.rersource OWNER TO newowner;

* alter role with Login password '*****'

> You can create role or a group 

> Best way is to create a group and assign permission to it 

> Then make a role a member of a group.

> `GRANT GROUP TO USER WITH INHERIT TRUE` : this makes a user a member of group inheriting all the permission.

> `SET ROLE role_name` : in case the INHERIT FALSE

> **NOTE**
> * When you create a role without any attirbute it inherits PUBLIC and it has right to view and access everything inside public.
> * Hierarchy of permission : 
    >> * Database : CONNECT, CREATE, ALL PRIVILEGES, TEMP
    >> * Schema : USAGE, CREATE
    >> * Object : CREATE, SELECT, INSERT, UPDATE, DELETE, TRUCATE, REFERENCE, TRIGGER
    >> * Routine : EXECUTE
    >> * Sequence : USAGE, SELECT/UPDATE
> * SYNTAX : `GRANT PERMISSION ON RESOURCE1, RESOURCE2, RESOURCE3 TO USER1,USER2,USER3` 
> * Role by default can only access resources owned by the role, When role creates a resource he is a default owner of it.
# Structured query language. 

* Every database has different subset of sql like mysql has different syntax, postgres has different syntax. 
* Core operations and standard queries of sql are same in all dbs following ANSI standard.
* Function, triggers, loops uses different in postgres and its called PL/pgsql equivalent to orcale's has PL/SQL and Microsoft's SQL server T-SQL.
    * Oracle : PL/SQL
    * Postgres : PL/pgSQL
    * Microsoft's SQL server : T-SQL


postgres has meta-commands like : 
* \l
* \d
* \dt
* \q
* \c

mysql has both meta-commands and database metadata-command langauge like 
* show databases;
* show tables;

# Administration level commands

### Create User
* CREATE USER user_name WITH PASSWORD 'pass_word';
* rembember here string is enclosed in single quote;



## Grant permissions : 
* GRANT ALL ON DATABASE db_name to user_name;

# DDL : Data defination langauge

* 

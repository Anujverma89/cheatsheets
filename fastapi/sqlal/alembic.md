# alembic : 
* Alembic is a migration tool used in python often with sqlalchemy. 


# alembic : 
* install alemibc using : uv add alembic
* adds alembic.ini /alembic/env.py, versions, .mako
* add a metadata , import models in env.py file
* check if connection url and user, pass is correct. 
* check if the user has right preveleges. 
* add a url in alembic.ini file 

* run command - `alembic revision --autogenerate` to generate a migration 
* run command - `alembic upgrade head` to upgrade to current
* run command - `alembic current` to see current version 
* run command - `alembic downgrade versionnumber` to downgrade to specific version 
* run command - `alembic history` to check history



## Now imagine a situation that you need to change something in database in production. 
* If you two options without migration tools : 
    * First delete everything and create new from scratch. 
    * Write manual SQL queries and run them 
* When we have migration tool like alembic : 
    * It tracks the changes in the code and matches with db. 
    * All the changes are generated as a code and later flushed in db.


## Alembic setup : 
* First install it using uv install alembic.


## Note : 
    * Don't delete any file or version if it is present in history
    * Don't delete file if it's trace is present in the database

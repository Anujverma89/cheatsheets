# SQL : Structured query language 



### DDL : Data definition language 
* Create database : CREATE DATABASE USER;
* Crate table : CREATE TABLE user( id PRIMARY KEY UNIQUE NOT NULL UUID, name VARCHAR(100))
* Insert into table : INSERT INTO  user VALUES('ANUJ VERMA')

### DML : Data Manipulation language
* Alter table : ALTER TABLE user ADD column age;
* Remove row : DELETE user where user.id = 14;
* Update data in row : 

### DQL : Data Query Language 
* Fetch data from database.
* Joins : Inner join, outer join, left outer join, right outer join, complete join

### Simple join query : 
```SQL 
    -- This query retrieves all employees who belong to the 'AI' department.

    -- 1. SELECT: Specify the columns you want to see (typically employee details).
    SELECT
        E.EmployeeName,
        E.EmployeeID,
        D.DepartmentName
    FROM
        -- 2. FROM: Start with the primary table (the 'many' side, Employee).
        Employee AS E 
    -- 3. JOIN: Connect the Employee table (E) to the Department table (D).
    --    We use INNER JOIN to only include employees that successfully match a department.
    INNER JOIN
        Department AS D ON E.DepartmentID = D.DepartmentID
    -- 4. WHERE: Filter the joined result set to only include rows
    --    where the DepartmentName is 'AI'.
    WHERE
        D.DepartmentName = 'AI';
```

# let's think of it as : 
* Department and employee : 
    * Many employee to one dept ( Many to one) 
    * One dept to many employee ( One to many) 
    * If there is a many to one relation there cannot exist one to one relations (truly)  

### TCL : Transaction control Language  
* Transaction control language 
### DCL : Data control language  
### PSQL : Procedural sql 





# NOTE : Relationship is derived and established at table level.
# Orphaned row : Orphaned row is a row which exists without parent .
# Cascade : works on like if something is done on parent should it be also done on child.
    * like delete on parent should also delete child. (True) 
# Soft-delete : make the isDelete property as true without deleting it.
# Hard-delete : actually delete data from table.
# Soft-delete is recoverable.
# Nullify: Set foreign key as null.
# Disable : Do nothing.
    
    


# NOTE : 
    * We establish relationship on both side of tables to make fetching easier.
    * It's always recommended to make it bidirectional for better fetching.



* **Ways to link**
    * Foreign key.
    * Junction table.


    
    
    

    
# On delete cascade : 
    * On delete cascade is triggered when parent row is deleted which refers to related row in the child table.
    
    
    
    
    
    
    
    
    
    
    
    
    
# DQL : 
### General Select
* Select * from table ;
* Select column1, column1 from table;


### Filtering select ( Where) 
* Select * from table where condition.



# Sorting (order by) 
    * DESC, ASC, Column Name , Default is Ascending.
    
* Select amount from Order where amount > 40 Order by Amount Desc
* Select * from customer order by country, firstName, surName
    * If Country is same, apply by firstName, if firstName is apply by surName.
    
    



# Relationship 
* One to One : One unique instance of A to one unique instance of B 
* One to many : One unique instance of A  to many unique instance of B 
* Many TO many : One instance Of A can have many instance of B and One instance of B and go to many instance of A no uniqueness.
1:1 → unique both sides

1:N → unique on the “many” side (B)

M:N → no uniqueness constraints; multiple rows can point to same A or B

















                        

# Beginner level SQL : 
* Clauses : 
    * SELECT
    * FROM
    * WHERE
    * GROUP BY : Group by is mostly used with aggregator function like avg(), sum(), count()
        * Group by is used to group rows based on similar data like username, countery, age, etc 
        * Group by creates a group of data with same grouping condition defined in group by condition.
        * We can use aggregates and columns in the group by condition only in select statement.
        * Group by creates a summary row it doesn't keep track of all the rows in a group. 
        * Window function conversly creates a summary, also keeps the rows with it.
        * It collapses the data into summary loosing all the row level details.
    * HAVING (NOTE : Groupby and having are used together)
    * ORDER BY colum ASC|DEC   
    * TOP 
    * DISTINCT 


# Intermediate : 
* Filter : 
    * Comparision :<, >, = , !=, <=, >=, <> not equal
    * Logibal : AND , OR, NOT
    * Range : Between 
    * Membership : In, Not in, Exists, Not Exists 
    * Search : Like

    * `Comparision :` 
        * SELECT * FROM user WHERE age >= 18; 
            * Checks row by row and creates ouput table satisfing the result
    
    * `Between ` : Between is inclusive [] Boundaries are inclusive : 
            * SELECT * from user where age between 24 & 40; 
            * SELECT * FROM user where age >= 24 AND age <= 40; 
            both are same

    * `In` is used to check the membership : 
        * SELECT * FROM user where degree In ("MBA","ENGINERR")
        * SELECT * FROM product where offer in ("Big Billion") `is big product in big billion`

    * `Like`
        * Search a pattern in a db;
        * % is anything, 0 or more occurance : start with A and end with J = A%J
        * _ 1 occurance of anything : _NUJ; can take BNUJ, CNUJ, DNUJ etc
        * SELECT * FROM user where name LIKE %j%; --> should have j in between


* Combining data : 
    * JOINs : Joins columns
         ________  _________
        |        ||         |
        |left tab||right tab|
        |Table A || Table B |
        |        ||         |
        |________||_________|

    * Inner
    * Left join
    * Right join 
    * FULL OUTER 
    * LEFT ANTI JOIN : SELECT * FROM A LEFT JOIN B ON A.ID == B.ID WHERE B.ID IS NULL;
    * RIGHT ANTI JOIN : SELECT * fROM A RIGHT JOIN B ON A.ID = B.ID WHERE A.ID IS NULL;
    * FULL ANTI : SELECT * FROM A INNER JOIN B ON A.ID = B.ID WHERE A.ID IS NULL OR B.ID IS NULL;
    * CROSS JOIN :SELECT * FROM A CROSS JOIN B; 

    
    * Set Operations : Combine rows : 
         ___________
        |           |
        |  table e  |
        |           |
        |___________|
         ___________
        |           |
        |           |
        |  table b  |
        |___________|

    * Union : SELECT * FROM user UNION SELECT * FORM customer ORDER BY username;
        * Lists out all the unique rows;
        * Takes additional time for computation;
    * UNION ALL : `(A U B)` SELECT * FROM user UNION ALL SELECT * FROM customer ORDER BY username;
        * Lists out all the rows be it unique or matching;
        * Takes no time for additional computation;
        * This can be used in place of union when we are sure that we have unique data;
    * EXCEPT : `(A-B)` SELECT * FORM user EXCEPT SELECT * FROM customer; 
        * Lists all the unique elements from user which are not in customer;
    * INTERSECTION : `(A n B)` SELECT * FORM user INTERSECT SELECT * FROM customer;
        * Lista all the data that is in both tables;

    * use case : 
        * When we have to apply same query on multiple similar tables we combine the tables and apply query just for once.
        * Excpet is used to check if all the data is migrated correctly, if the result of except for two tables is empty means all the data is migrated successfully.
    


    * Multi-join : Multi table operation 
        * SELECT Orderid, Customer Name, Product Name, Sales Amount, Product Price, Salesperson's name FROM orders INNER JOIN customer on orders.customer_id = customer.customer.id INNER JOIN product ON order.product_id = product.id INNER JOIN  employee ON orders.salesPersonID = employee.id



# SQL functions : 
    * SINGLE row functions
        * String
            * CONCAT : SELECT first_name, last_name, CONCAT(first_name," " , last_name) AS full_name FROM patients LIMIT 30;
            * UPPER : SELECT UPPER(first_name) FROM patients LIMIT 5;
            * LOWER : SELECT LOWER(first_name) FROM patients LIMIT 5;
            * TRIP : SELECT TRIM(frist_name) FROM patients LIMIT 5;
                * TRIM removes all the leading and trialing spaces.
            * REPLACE : REPLACE('VALUE', 'replaceable', 'replacement')

            

            * LEN : SELECT first_name, last_name, LEN(first_name) AS first_name_len FROM patients Limit 30;

            
            * LEFT() : SELECT LEFT(first_name, 2) FROM patients;
            * RIGHT() : SELECT RIGHT(first_name, 3) FROM patients;
            * SUBSTRING : SELECT SUBSTRING(first_name, 5, 15) AS stripped  FROM patients;

            
        * Date&Time : These functions are used to manuplate date and time
            * DAY
            * MONTH
            * YEAR
            * DATEPART
            * DATENAME
            * DATETRUNC
            * EOMONTH

            * FORMAT
            * CONVERT

            * DATEADD
            * DATEDIFF

            * ISDATE
            * AGE
            * TO_CHAR
            * TO_DATE

        * Numberical
            * ROUND : used for roundup for 5 and above it's rounded by adding 1 
            * SELECT ROUND(unit_price, 3) FROM products;
        
        
        * Null : null means nothing, no int, no string, no empty string no "NULL" its NULL 
            * ISNULL 
            * COALESCE
            * NULLIF
            * IS NULL : THIS IS MORE OF CONSTRAINT VALIDATOR THEN BEING A FUNCTION ITSELF
            * IS NOT NULL : THIS IS ALSO SIMILR TO IS NULL



    * MULTI row functions
        * Aggregate
            * COUNT 
            * SUM 
            * AVERAGE
            * MIN 
            * MAX
            
# Window functions - (It is an analytical function)
* Window functions are like group by they helps to run aggregation fucntions like MIN(), MAX(),AVG(), SUM(), COUNT() but without loosing the row level details from the columns.
![alt text](image-4.png)
* It is used for advanced data analysis.

* It is used when we need aggregation data and also row level details.
    * it has three main types of functions 
        * Value function : LAG(), LEAD(), FIRST_VALUE(), LAST_VALUE() `they are used to get the values from another row`
        ![alt text](image-2.png)
        * Aggregation function : MIN(), MAX(), COUNT(), AVG(), SUM() 
        * Rank functions : ROW_NUMBER(), RANK(), DENSE_RANK(), CUME_DIST(), PERCENT_RANK(), NTILE()
        ![alt text](image-3.png)
* Window function can only be used with `SELECT and ORDER BY.`
* Window function `cannot be nested inside another window function.`
* Window function only works after a `where clause` 
* Window function `can be used with group if group by is a part of a Window function i.e. same column.`


```sql
    SUM()|value|aggregartion| Rank OVER(Partition BY, ORDER BY, FRAME) 

    --window function
    SELECT *,count(country) OVER(PARTITION BY country order by country)AS country_count from customers;
    --window function
    SELECT *,count(country) OVer(PARTITION BY country, city order by country)AS country_count from customers;
    -- you can combine multiple parameters in a partition by to grate more graneular groups like country, city etc 
    
    -- if you do just OVER() you will apply window functions on entire data 
    -- if you apply a PARTITION BY, you will apply window function on specific group like a group of country and city
    -- if you apply a FRAME, you will apply a window function on a subset of a group created by PARTITION BY "Frame creates a subset"
    -- order by is used to order the rows in a output like ASC , DESC


    -- frame, It has to be used with ORDER BY, AND LOWER BOUNDRY MUST COME BEFORE THE HIGHEST BOUNDRY
    Rows, RANGE between
    - Current row, Unbounded preceding, N preceding - LOWER BOUNDRY
    - Current row,, N following,Unbounded following - HIGHEST BOUNDRY
    -- UNBOUNDED IS START OR END DEPENDS ON PRECEDING OR FOLLOWING
    -- N IS NUMBER OF ROWS AFTER CURRENT OR BEFORE CURRENT DEPENDS ON PRECEDING OR FOLLOWING
    -- CURRENT ROW IS CURRENT ROW : 
    -- SIZE OF SUBSET IS FIXED AND IT IS A SLIDIING WINDOW THE BOUNDRY DEFINES THE SIZE AND LIMIT OF BOUNDRY


    -- General Syntax : 
    SELECT WINDOW_FUNCTION() OVER(PARTITION BY parameter, ORDER BY parameter, FRAME ROW BETWEEN 1 PRECEDING AND 1 FOLLOWING)

    SELECT *,city, SUM(height) OVER(PARTITION BY city order by height) FROM patients;

    SELECT *,city,SUM(height) OVER(PARTITION BY city) AS height_sum, RANK() OVER(PARTITION BY city) AS height_rank FROM patients;
   
```


# CASE STATEMENT : 
* CASE is used as if else condition
* It can be used to transform the column data or can be used to filter something but have to return true or false like 1 or 0;
* `Keywords` :  CASE, WHEN, THEN, END
* CAN have multiple when then combined with else, 
* It is more like a swtich in programming langugages
* If none of the conditions are met it returns the value specified in else condition.
```sql
    case
        when case 1 then result
        when case 2 then result 
        when case 3 then result 
        when case 4 then result 
        else defaultresult 
    end

    -- when the first condition is met it doesn't check for the next condtions and returns form there itself 
```


# Subquery : 
* Subquery can be used to combine two or more queries to fetch result.
* Subqueries can result  : `Table, scalar , Vector(Column), Vector(Row)` 
* Subqueries can be used in `SELECT, FROM, WHERE, JOIN`
* types : 
    * Co-related
    * Un-related 


* RULES : 
    * Subqueries are executed before any query. 
    * It's result is used in main query.s
    * You can use caluses like IN, ANY, ALL.


```SQL
    SELECT * from patients where  height > (select avg(height)from patients) ORDER BY patient_id;
    SELECT * from patients where  height = (select ROUND(avg(height),0) from patients) order BY patient_id;
```



# CTE : Common Table Expression 
* You can think them of a function in programming langauge that you can call whenever you need it.
* Common table expression are defined statements that can be used with in query multiple times. they are similar to subquery but can be refrenced any no of times inside a main query.
* It is defined using `with` claues e.g `with cte_name as`
* CTE is defined first unlike subquery which can be written wherever it is used.

* RULE : 
    * You cannot use   `Order By` in `Views`,`In Line function`, `Derived tables`, `Sub quereis `, `Common table expression`
    * You can use nested CTE's inside a CTE which will depend on the parent CTE so it becomes a dependednet cte 
    * It is recommended to use Less number of CTE's from 1 - 5 for one query.
    * Think of refactoring and putting multiuse case in single CTE.


* types : 
    * Recurssive : Keeps calling itself.
        * It has two queries inside cte
        * recursive query : `This helps to run query recursively`.
        * anchor query : `This is main query`.
    * Non-recurssive : Exectues only once without repetation. 
        * Standalone CTE
        * Dependendent CTE or Nested CTE 

![alt text](image-7.png)
```sql
    with `course_cte` AS(
        SELECT * FROM course WHERE course.student_id IS NOT NULL;
    )

    -- SELECT all the students who have subscribed to the course.
    SELECT * FROM student JOIN `course_cte` on student.course_id = course_cte.course_id;



    -- SQL query : 
    with admission_cte as (
	    select * from admissions where patient_id > 10
    )
    select * from patients left join admission_cte on admission_cte.patient_id = patients.patient_id;


    -- recursive queries 

    with recur_cte as (
        --anchor query
        select 1 as number 
        Union all
        -- recursive query
        select number+1 from recur_cte where number < 3000
    )	

    select * from patients join recur_cte on patient_id = recur_cte.number;

```


# VIEWS : Virtual Table 
* Views are virtual table that has a query associated with it which fetches the data from underlying table.
![alt text](image-8.png)
![Layers](image-9.png)
![alt text](image-5.png)
![alt text](image-10.png)
* User query -> Virtual table(Views) -> Query -> Underlying table.
* They don't have a physcial data, they are just a virtual data.
* views are used to write a central logic often grouping multiple complex queries as a view. then a user can query view.
* Often improvement of CTE when we have multiple CTE. 
* DDL IS USED TO CREATE A VIEW .

* Use cases of views : 
    * It is used to presist complex business logic - queries as views.
    * It acts as an abstraction to hide complex queries. 
    * It helps to maintain secruity of some confidential data by exposing a wrapper around it as a view. 
    * It helps to flexiblity cause we can change the underlying architecture of a system without making users to think about adhering to changes. 
    * It helps in data warehousing by helping to create a virtual data mart that can be modified whenever needed.
    * You can adopt to different locale.

```sql
    CREATE VIEW oneview AS(


    )

    DROP VIEW oneview;


    CREATE VIEW doc AS
	SELECT * from admissions Full outer join doctors on admissions.attending_doctor_id = doctors.doctor_id

    SELECT * from doc;


    -- UPDATE VIEW
```

# CTAS ( Create table as select)
* Similar to view but with exact physical tables.
* Use case :
    * Similar to the Views but when you want faster queries than view becuase table is created at run time. 
    * We manually have to refresh the table to get the new data
    * Take a snapshot of a data using CTAS
    * 

```sql
    BEGIN;
    -- 1. Drop the old table snapshot
    DROP TABLE IF EXISTS active_customers_snapshot;
    
    -- 2. Re-run the CTAS to make a fresh copy
    CREATE TABLE active_customers_snapshot AS
    SELECT customer_id, first_name, last_name, email
    FROM customers
    WHERE status = 'Active';
    COMMIT;
```

# TEMP Tables : 
* Temp tables are like a dev env to play with data and update the table once they are good to go. 
* They are stored in the temp area of the database.
* They are mostly used in data analystic where we have to perform heavy modification on the database but we cannot change the original data.
* They are used in ETL
```sql
    CREATE TEMP TABLE temp_active_customers AS
    SELECT 
        customer_id,
        first_name,
        last_name
    FROM 
        customers
    WHERE 
        status = 'Active';
```


# Table : 
    * Table are strucutres that are designed to hold data in cells managed in ROWS and COLUMNS.
    * Types : 
        * Permanent : system catalog or user section of the database 
        * temporary : temp area of database.
    * they are sotred in the files behind the scenes on the disk
![alt text](image-11.png)
![alt text](image-12.png)
![alt text](image-13.png)



# Stored procedures : 
* Stord procedures are compiled SQL queries stored in the database to avoid unnecessary and repetative query writing.
* It is compiled and optimized since db server sets up a execution path for the stored procedures.
* Procedural language is used to write Stored Procedure.
* Stored procedures can be triggered 
    * Manually - using Exec procedure_name
    * Triggers - On specific event 


```sql
    CREATE PROCEDURE us_paitent AS (
        BEGIN
        SELECT * FROM patients where country = "US"
        END
    )

    -- create a variable named 
    CREATE PROCEDURE find_patient AS @country NVARCHAR(50)(
        BEGIN
        SELECT * FROM patients WHERE country = @country
        END
    )

    -- DEFAULT VALUE 
    CREATE PROCEDURE find_patient_default AS @country = 'USA'(
        BEGIN
        SELECT * FROM patients WHERE country = @country
        END
    )

    -- CALL STORED PROCEDURE
    EXEC us_paitent

    -- EXECUTING STORED PROCEDURE WITH PARAMETERS 
    EXEC find_patient @country = 'US'

    -- CALLING DEFAULT VALUE PARAMETRIZED PROCEDURE 
    EXEC find_patient_default -- DEFAULT 'USA' WILL BE PASSED FOR THIRD QUERY


    -- Using stored procedures to write variable s

    CREATE PROCEDURE print_and_return @country  = 'USA' AS(
        BEGIN

        --Declaring variables 
        DECLARE @Totalcount INT, @User VARCHAR(100);

        SELECT 
            @User = user_id,
            @Totalcount = COUNT(*) FROM user GROUP BY user_id;
        END

        PRINT 'THE TOTAL COUNT FOR' +@User + ' IS ' + @Totalcount ;

        --IF ELSE
        IF (SELECT 1)
        BEGIN
        END

        ELSE
        BEGIN
        END


        -- TRY CATCH
        BEGIN TRY
        
        END TRY

        BEGIN CATCH 
            PRINT(ERROR_MESSAGE)
            PRINT(CAST(ERROR_NUMBER() AS VARCHAR))
            PRINT(CAST(ERROR_LINE() AS NVARCHAR))
            PRINT(ERROR_PROCEDURE())
        END CATCH
    )

    -- YOU CAN ALSO USE IF ELSE 

    -- HERE WE HAVE DECLARED THE VARIABLES Totalcount AND User 

    -- HER
```

# Triggers : 
* Triggers are the events that trigger the execution of a stored procedure automatically rather then running stored procedures manually using `exec procedure` command
* Types of triggers BY EVENT TYPE: 
    * DDL triggers : CREATE, ALTER, DROP 
    * DML triggers : INSERT, UPDATE, DELETE 
    * LOGON : Successfull authentication
* Types by running time : 
    * Before : Before the query query of trigger.
    * After : After the trigger is completed 
    * Instead of : bypasses the original query and runs stored procedure 
    

# Indexes : 


# Execution plan : 



# Partitions :
    * Partitions are uesd to logically divide large data into small manageable data tables. 
    * They can be done in two ways : 
        * Storing them in same hardware : Partition 
        * Storing them on diff system : Sharding
    * Partition functions are stored in sys.partition_functions
    * They can be done on same boundary like data, region , age , user_id.
    * They are done by creating partition functions
    * They are stored in sys.partition_functions 
    * you can create filegroups
        * file groups can be accessed using sys.filegroups

![alt text](image-14.png) -- create parition function
![alt text](image-15.png) -- create parition filegroup
![alt text](image-16.png) -- create parition scheme `assign partition function to a file`


```SQL
    CREATE PARTITION FUNCTION partion_function AS(


    )

    -- ADD FILE GROUP NAME
    ALTER DATABASE db_name ADD FILEGROUP file_group_name;

    --CREATE FILE GROUP 
    ALTER DATABASE db_name ADD FILE(
        NAME = '' --Logical Name
        FILENAME = "/var/lib/postgresql/16/main/base" --PATH OF DATA
    )TO FILEGROUP file_group_name;
    

```

# NOTE : 
    * We can display the calculated result based on the functions we use like Len(first_name) as first_name_len in the table as a column;
    * Max() applied on date gives a most recent date 


# Postgresql specific : 
    * TOP -> LIMIT 100 : `SELECT * FROM user LIMIT 100`;
    * DATA-NEW DATA - DIRECT DATE manipulation
        * select YEAR(p.birth_date),day(p.birth_date), month(p.birth_date), current_timestamp-p.birth_date AS date_diff_year FROM
            patients AS p INNER JOIN patients AS p2 ON p.patient_id = p2.patient_id where yEAR(p.birth_date) IS 2005;

# Data scan : 
    * first index : so create an index on the column which you will probably use to query.


# Queries 
```sql
    
    SELECT first_name, last_name, LEN(first_name) AS first_name_len FROM patients Limit 5;
    SELECT upper(first_name) FROM patients LIMIT 5;
    SELECT lower(first_name) FROM patients LIMIT 5;
    SELECT first_name FROM patients WHERE first_name != TRIM(first_name); 
    select patient_id, REPLACE(first_name,'a','xxxxxxxxxxx') FROM patients LIMIT 10; --applied on a row's first_name
    -- LEN, REPLACE, CONCAT, UPPER, LOWER 
    -- every function takes a value and when applied in sql it goes and take value of column for every row like  REPLACE(first_name,'a','xxxxxxxxxxx') for every row wherever first_name has a is replaced by xxxxxxxxxxxxx



    SELECT * FROM patients;
    select allergies,first_name, count(allergies) AS allergies_count FROM patients group by allergies, first_name order by allergies;
    SELECT * FROM patients WHERE allergies == "Environmental";
    select * FROM patients WHERE allergies == "Tylenol" AND first_name == "Chris";


    -- numerical : 
    SELECT ROUND(unit_price, 3) FROM products; -- 3 is the number of digit to keep after decimal 0 means nothing after decimal
    select ABS(-10) as pointer; -- RETURNS THE ABSOLUTE POSTIVE NUMBER
    select RAND() AS random; -- GIVES A RANDOM NUMBER BETWEEN 0 AND 1 
    SELECT floor(56.10) AS floorr; -- ROUNDES DOWN TO THE NEARTEST LOWEST INTEGER
    SELECT CEIL(56.10) AS floorr; -- ROUDES UP TO THE NEARTEST HIGHEST INTEGER



    select yEAR(p.birth_date),day(p.birth_date), month(p.birth_date), current_timestamp-p.birth_date AS date_diff_year FROM
        patients AS p INNER JOIN patients AS p2 ON p.patient_id = p2.patient_id where yEAR(p.birth_date) IS 2005;

    
    -- NULL functions are here 
    SELECT IFNULL(allergies, 'baseten') as modified_allergies FROM patients; -- this is similar to coalesce if the allergies is null it replaces as baseten
    SELECT * FROM patients;
    SELECT COALESCE(allergies,'NOBERO') AS Modified from patients; -- replaces NULL with NOBERO in the allergies column
    SELECT NULLIF(allergies, 'Penicillin') as penicillin_null from patients; --if allergies is Penicillin it is replaced with NULL 
    SELECT * FROM patients WHERE allergies is NULL;
    SELECT * FROM patients WHERE allergies is NOT NULL;



    -- AGGREGATE FUNCTIONS : 
    SELECT MAX(birth_date) FROM patients;
    SELECT COUNT(patient_id) FROM patients;
    SELECT SUm(birth_date) FROM patients;
    SELECT min(birth_date) FROM patients;
    SELECT avg(height) FROM patients;


    -- CASE AND END WHEN & THEN 
    SELECT patient_id, first_name, last_name,
    
    CASE
	    WHEN gender == 'M' THEN 'MALE'
        WHEN gender == 'F' THEN 'FEMALE'
        ELSE 'THIRD'
    END gender
    FROM patients;


    SELECT city,
    COUNT(case WHEN allergies IS not null THEN 1 END) AS with_allergies,
    COUNT(case WHEN allergies IS null THEN 1 END) AS without_allergies FROM
    patients group by city;

    select counT(city) from patients group by city having city = 'Ancaster';




    /*
    select city,
    COUNT(where allergies is not null) AS with_allergies,
    COUNT(where allergies is null) AS without_allergies FROM
    patients group by city;

    select counT(city) from patients group by city having city = 'Ancaster';

    select *,current_timestamp - birth_date as age, count(height) as total_height from patients group by height having max(height) order by height desc;

    select height, count(height) from patients group by height;
    select * from patients where height is 222;

    select * from patients;

    select count(first_name), first_name,birth_date city from patients group by city;

    select * from patients where city = 'Ajax';
    */


```


# TIME STAMP OR DATE TIME ; 
* YEAR-MONTH-DATE HOUR:MINUTES:SECOND


# Data analystic SQL : 
    * CTE 
    * VIEWS
    * WINDOW FUNCTIONS 


## Similarities : 
    * Winodow function || Group by are similar with some differences of details based on granularity
    * Subqueries and CTA are simialr with some differences obviously.

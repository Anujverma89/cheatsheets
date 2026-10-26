# Software engineering : The Management part of Software.

# Software process : 
    * Set of related activities that leads to the production of the software. 
    * Given below are the software processes.

# Steps : 
1) Requirement analysis or requirement gathering (SRS - Software requirement Specifications) 
2) Software Design (SRS, SDD : Software Design Description) 
    1) HLD(High level design) 
        * This is also called system design
        * Architecture 
        * Major components
        * Their interactions
    2) LLD(Low level design) 
        * Modules
        * Data strucutres
        * ALgorithms 
        * Interfaces.
        * classes 
    3) Deliverables : 
        * UML Diagrams 
            * Class
            * Sequence
            * Entity Relation diagram (Database) 
            * Activity Diagram 
    4) Software quality assurance : 
        * Techniques : 
            * Code reviews.
            * Inspections 
            * Auidts.
            * Testing

3) Development 
    * Start coding with respect to design
    * Follow industry standard coding and best practices.
    * Use VSC ( Version Control System) 
    
4) Testing 
    * Unit testing
    * Integration testing
    * Regression testing
    * System Testing
    * Acceptance Testing

5) Deployment 
    * Move software to production.
    * DevOps 
    
6) management 
    * Maintenance 
    * Bug fixing
    * performance Report etc 


# Common Terms : 
1) Refactoring 
2) Bug fixing
3) Patching
4) Code Reviews
5) PR : Pull Request
6) Merge 


# SDLC ( Software development life cycle) 
* SDLC : Defines the entry and exit points for different phase in software process.

### Different models used in SDLC : 
* **Waterfall :** 
    Setps : 
        1) Feasiblity test
        2) Requirement gathering
        3) Design
        4) Development 
        5) Testing 
        6) Deployment & Maintainance.
    
    * Here output of one step is the input for the another step.
    * It's sequential process.

* **Prototype model**
    * Requirement gathering
    * quick design
    * Refine Requirement
    * Build Prototype
    * development 
    * Testing
    * Deployment & Maintenance.
    
* **Incremental process**
    * Product is release in different phases.
    * RE(Requirement gathering)
    * Design
    * Development 
    * Testing
    * Refine and reiterate the process.
    
* **Agile Development**
    * Steps : 
        * Plan 
        * Design 
        * develop 
        * test 
        * Deploy
        * Iterate
        * Repeat
        
    * Sub methods : 
        1) Scrum 
            * plan 
            * Build
            * Test
            * Reviews
                1) Team 
                    a) product owner 
                    b) Scrum manager (Team lead) 
                    c) Team :[ Designer, Developer, tester, Devops Engineer]
                    
                2) Product backlog : product is divieded into differnet features and phases 
                    1) Each feature is independent and is delivered in one phase.
                    2) Each feature is called backlog.
                    eg.
                        a) email feature (product backlog 1) 
                            1) plan
                            2) build 
                            3) test
                            4) deploy 
                            
                        b) payment feature 
                            1) Plan 
                            2) build 
                            3) test
                            4) deploy
                            
                3) Deside the priority for each backlog.
                    eg. email is 1st and paytment is second.
                    
                4) Now write the user stories for priority backlogs.
                
                5) Now start a sprint backlog 
                    * In sprint backlog we start the development.
                    * the Sprint backlog is specially between 2 and 4 weeks.
                    * After the sprint backlog there is a meeting and next iteration will be released.
                6) There is a daily scrum saying that there is a daily to discuss the progress.
                
                            
                
        2) Kanban
            * We are assigining differnet features at differnet stages and we are building it 
            
            1) Stories 
            2) To Do 
            3) In progress
            4) Testing
            5) Deployment  
            
            6) Everything works in iterations.
        
        

# Problems in software engineering : 
1) Inadequate requirements
2) Insufficient time 
3) Lack of resources.
4) Poor planning 


# Steps in Requirement analysis (what phase)  : 
    * 1) Requirement gathering :
        * Usecase diagram 
    * 2) Requirement analysis  : 
        * DFD diagram 
        * Er diagram 
        * User flow diagram 
    * 4) Review : 
    
    

# Technical diagram : 
## A) Structure Diagram 
1) Class diagram. (can be used as direct design to code)
2) Entity relation diagram. (can be used as direct design to code)
3) Component diagram.
4) Deployment diagram. 
5) Package diagram.
6) Object diagram.

## B) Behavior diagram.
1) Use case diagram. 
2) Sequence diagram.
3) Activity diagram.
4) State machine diagram. (can be used as direct design to code)
5) Communication diagram.


## System system design diagram: 

# UML : Unified modeling language is a language of visualization that helps us to understand the system in visual form.







# SDD ( Software design description) 
* Input -> SRS : Output - > SDD 
* Design must add everything in design (Data, functional and behavioural domain) 






# Start : 
    * Client comes with problem statement.
    * **Software Feasibility** : We asses weather it will be a good idea to launch a software for this problem statement.
        * If feasible we move towards the requriement engineering.
    * We try to understand the requirement from the client using several techniques like interview, brainstorming, making usecase diagram etc.
     **Requirement Engineering**
        * Requirement Elicitation 
            * Use case diagram approach 
            * Fast approach 
            * SQD approach 
        * Requirement Analysis 
            * DFD.
            * ER Diagram.
            * Flow Diagram.
        * Documentation 
            * Follow the standard of the documentation.
        * Review the SRS
        * the document created at this phase is Software Requirement Specification.
        
        
        
    * **Software quality attributes**:
        1) Scalable, 
        2) Understandable, 
        3) Correct, 
        4) Maintainable,
        5) efficiency,
        6) Funtinality, 
        7) Reliability.
            
            -> Test software on three main benchmarks : 
                1) Operation : [Correctness, Reliability, efficiency, integrity, usability]
                2) Revision : [Maintability, Reusability, Interoperability ] 
                3) Product transition : [ Portability, Reviability, interoperability ]
            -> Quaility factors : 
                1) measureable erros 
                2) Unmeasurable erros.
                
    * **Software and business guidelines** CMM : Capability Maturity Model.
        * Level 1: adhoc (usally random decision are taken ) 
        * Level 2: managed (Repetable actions are taken) 
        * Level 3: Defined ( Processes are standardized, defined] e.g. macd's sop
        * Level 4: Quantitively managed [ Responsiblity is taken by business owner, They manage not just product but also service if any problem occurs] 
        * Level 5: In this companies tries to eliminate the problems faced by peoples.

        
    * **Design phase**
        1) * Interface design : Big picture of a system.
        2) * Architectural diagram : Breaking big picture of app into small parts modules.
        3) * Detailed diagram : Writing basica/mintue details in diagram. 
        4) * Strucuture chart diagram.
            * Break the entire system into small modules from top-down bottom.
            * Each module will be a black box, we just care about the input given to the module and the output that we get from the module.
            * **Components**
                1) * Modules : Small independent part of a big system. types are : 
                    1) Control module : Main module that can have any sub module.
                    2) Sub module : Sub module is a module which is a child of control module.
                    3) Library module : Library module is a module which can be called from any other module. 
                2) Conditional case : Control module can select any of the sub module based on some condtion.
                3) Loop module : Control module can call sub module for any number time using loop.
                4) Data flow : How the data flows between different modules in  a system.
                5) Control Flow : How the control flows between different modules in  a system.
                6) Physical storage : Where data is stored like database server/database server machine.
         5) * Pseudocode : Writing pseudo code for each modules.
         6) **Modular Architecture**
            * Two major concepts :
                * Cohesion : How related the components/tasks inside the modules are. Highest level of cohesion is more appreciated.          
                * Coupling : How dependent two modules are. least dependency is highly scalalbe.
    
        **black box** : Are we build right product. Cares for input and output.
        **White box** : Are we building product right. Cares about the internal details.
        
        **Design approach**: 
            * Breaking the software into components from can be done in two many ways : 
                1) Top to Bottom approach. 
                2) Bottom to Top approach


        **Time and cost Estimation**
            * KLOC : Kilo line of code
            * Function pointer : FP 
            * COCOMO 
            
            
    * **Coding**
        * At this phase we acutally conver the design into code*
        * Follow some coding standards : 
            1) standard naming conventions 
            2) Formatting 
            3) Comments and documentation 
            4) Error handeling 
        
        * Follow coding styles : 
            1) SOLID 
            2) DRY 
            3) Modular architecture 
        
        * Design standards : 
            1) Architectural design 
            2) Component modularity 
            3) Interface design 
            4) Scalablity and performance 
        
        * Enforcing compliance : 
            1) Code reviews
            2) Automated Tools 
            3) Continious integration 
            4) Training & education 
        
        * Software qualities  : 
            1) Consistent 
            2) High quality 
            3) Maintainable 
            
        
    * **Testing**
        * Unit
        * Integration 
        * System 
        * white/black box
        * alpha/beta
        * user accpetance
        * regression
        * stress testing
        * boundary value testing
        * Equivalence partioning 
        * Graph based testing 
        * fomral technical review
        * Walkthrough 
        * Code inspection 
    
    * **deployment**
        * Devops.
    
    * **Maintenance**
        1) Corrective : To correct user bugs.
        2) Adaptive : extending system to adopt new environment.
        3) Perfective : Improving performance and adding new features to map user needs.
        4) Preventive : Anticipating and correcting future errors


    * **Software re-engineering**
        * It is a approach which is used to restrucutre and migrate the legacy systems over new technology.
        * We use the approach of reverse engineering to perform this task.
    
    * **Version Control and Assignment**
        * Major.Minor.Patch
    
    * **Resource allocation**
        * How to distribute resources such that the work is done on time along with maintaining the quality of the software.
    * **Resource Leveling**
        * Extending or managing the schedule of the project in case we resource which is fluctuating like if more resource reduce time, if less resource increase time.
    * **Software risk Analysis and Management**
        * Identify all the risks that may occurs to the software.
        * Try to eleminate the risks in a preventinve measure not a reactive measure.
        
    * **Resource Allocation in agile**
        * In agile teams, resources, might be allocated based on different factors such as team velocity, priority of user stories and size of tasks.









# How software engineering is used in real life software development practically. 


🧠 1. Software Requirement Analysis (SRS)
🔹 Why it matters:
Before you write a single line of code, you must understand what the user wants.
In real life, this becomes your feature list, user stories, or project scope document.
💼 Practical form:
Writing SRS → converted into product requirements (PRD)
Using Jira / Notion / Trello to manage features and user stories




🧩 2. System Design (High-Level + Low-Level)
🔹 Why it matters:
This is the blueprint of how your system will actually work.
Prevents major mistakes before coding.
💼 Practical form:
High-Level Design → Architecture diagrams (frontend-backend-database)
Low-Level Design → APIs, database schema, classes, and flow diagrams
🧰 Tools: Draw.io, Lucidchart, Mermaid, Whimsical







🧱 3. Data Flow & Database Design
🔹 Why it matters:
You need to know how data moves and is stored — otherwise, your app will break or slow down.
This is the foundation of scalability and data integrity.
💼 Practical form:
Designing ER diagrams, normalization, indexes, foreign keys
Using SQL (MySQL, PostgreSQL) or NoSQL (MongoDB) effectively





⚙️ 4. Modular Programming & Design Principles
🔹 Why it matters:
Keeps your code clean, maintainable, and reusable.
Prevents your app from becoming a “spaghetti codebase.”
💼 Practical form:
Using SOLID, DRY, and KISS principles
Writing independent modules/components in React, Node.js, Django, etc.
Applying OOP or functional design where suitable






🧪 5. Testing
🔹 Why it matters:
Every real-world software is tested before release — bugs cost money.
💼 Practical form:
Unit tests (test individual functions)
Integration tests (test data flow between modules)
UI tests (Cypress, Selenium)
API testing (Postman, Jest, PyTest)







🚀 6. Version Control & Collaboration
🔹 Why it matters:
No team works without Git.
Helps you manage versions, branches, and releases.
💼 Practical form:
Git / GitHub / GitLab
Branching strategy (main, develop, feature)
Pull requests & code reviews






🔄 7. Software Development Life Cycle (SDLC)
🔹 Why it matters:
Real-world projects follow iterative development — not one-shot builds.
💼 Practical form:
Agile / Scrum / Kanban → weekly sprints, standups, retrospectives
Tools: Jira, ClickUp, Trello






☁️ 8. Deployment & DevOps Basics
🔹 Why it matters:
Software must run somewhere (servers, cloud, etc.)
💼 Practical form:
CI/CD pipelines (GitHub Actions, Jenkins)
Docker, AWS, DigitalOcean
Monitoring logs and performance






🧰 9. Maintenance & Versioning
🔹 Why it matters:
Every software evolves — fixing bugs, adding new features, updating dependencies.
💼 Practical form:
Semantic versioning (v1.0.0 → v1.1.0 → v2.0.0)
Backups, migrations, changelogs






🔐 10. Security & Quality
🔹 Why it matters:
Real apps must protect data and follow security best practices.
💼 Practical form:
Input validation, authentication, encryption
Using tools like JWT, OAuth, HTTPS, Helme

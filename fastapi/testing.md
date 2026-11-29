# Testing : 
    Requirement
    Deliverable/ Delivered 
    Testing helps to validate if the delivered/deliverable matches what the requirement.


# Verification & Validation : 
    * Verification : To verify if we have build product what ever was specified ( build a product right)
    * Validation : Check if we have build a right product(what user actually wants)


# Document : 
    * Software requirments are usually like what user thinks he wants not what he actually want.
    

# Process & Procedure : 
    * Process : The overall task we want to achieve. 
    * Procedure : How can we achieve the given task.


# Aduit & Inspection : 
* Audit : A systematic and deep review of internal workings, policies, standards to ensure the quality and fairness.
* Inspection : To examine the event or condition and derive a conclusion from the same.


# QA(Quality assurance) & QC(Quality control)
* Quality assurnace is a process and steps to ensure a quality product at first place.
* Quality control is a way to check if the product is a quality product by testing and inspecting.


# Testing and debugging : 
* Testing is to find erros, bugs.
* debugging is the process to resolve bugs.


# Automated testing
* You can convert the manual test cases into automated testing using some tools like github actions and workflow.


# Manual testing
    * Unit
    * Integration
    * Functional/system
    * E2E
    * UAT 

# Software testing methods : 
    * Black-Box
    * White-Box
    * Grey-Box

# Software testing level : 
    * Functional testing
        * Unit
            * each independent component 
        * Integration : 
            * bottom up 
            * top bottom 
        * System testing : 
        * Regression testing : to avoid the side effect of changes.
        * Alpha : developers and tester
        * Beta : Sample of real users

    * Non-functional testing
        * Performance : 
            * Load 
            * Stress
        * Security 
        * Usability
        * portability


# Testing : 
* Test cases : 
* Test scenerio : e.g. Verify user login 
    * Test scenerio is a functionality we are trying to test.
    * Scenerio is a situation we want a system to test for.
* Test strategy : Overall high level strucutre for testing
* Test plan : Execution of test strategy
* Test environment
* Test suite : Collection of all test cases.

# Strategy and planning : 
* Strategy is a overall state transition system where events are dependend on environment and try to optimize the desired output.
* Planning is a step by step algorithm to navigate through that environment.


# Scene & Scenerio : 
* Scene : A glimpse of any particular event.
* Scenerio : An imagined and hypothetical situation.

# Artifact : 
* Things which are skillfully and intentionally developed by humans.

# Test case design technique : 
* Equivalence partition - Divide the data into equal parts 
* Boundry value analysis - (BVA Test the boundary input values) 
* Decision table testing
* State transition testing
* Error guessing
* Pairwise testing

# Test prioritization
* what feature deserves more attention while testing.



# Risk based testing
    * Test features and functions with higher risks.
    * Identify what needs the attention


# Pre conditions and post conditions


# Test data : 
    * Static data
    * Dynamic data
    * Database fixtures
    * Factory produced data.


# Flow : 
    * Create a strategy.
    * Create a plan
    * Write test case
    * Create a suite.
    * deploy as an automated test suite.



# Dependency isolation : 
    * Test components independenlty using by mocking.


# Test doubles : 
    * Test doubles are used to pass the fake dependency to test cases.
    * Objects or components which replaces the real dependencies 
    * Types of test doubles : 
        * Fake : Like real but without delays, adjusted with real time memory updates.
        * Spies : To track the action
        * Dummy : Just used to fill the gap.
        * Stub : For fixed response.
        * Mock : For behaviour verification (like something is done atleast for once).


## Flaky tests :   
    * Unreliable test cases, or test cases with no determinisitc output.


## Note : 
    * Why do we perform unit testing and not integerated testing direclty ? 
    * Becuase if something fails we are left with no clue what has failed.

    * If your end system runs perfectly well, why do you need to test it ? 
        * It may break at some case corner cases.
        * It may break due to some combination of malicious input.



## Pytest : 
    * Pytest is a testing framework used to automatically test python code and check if it works correctly.


## Separate : 
    * Development
    * Testing 
    * Production


## Pipeline : 
    * code management (github)
    * CI/CD : Github actions or jenkins or gitlab CI
    * Automated testing : pytest
    * Browser automation : selenium / playwright
    * Containerization : Docker
    * Deployment & orchestration : Kubernetes

## Selenium : 
    * Browser automation tool/library that launches real browser to perform some action in the browser.


# Workflow : Step by step actions.
# Runners : where code actually runs


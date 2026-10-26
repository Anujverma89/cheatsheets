# Phases in git 

Git : Version control system (VCS) 
* STEPs :


## Working directory 
1) Initialize it : 
    a) git init 
    b) git clone "repolink"
* **Indicators**
* M : Modified ( File which was tracked and modified) 
* U : Untracked ( A brand new file git has never seen before) 
* A : Added ( File which is being tracked but not modified) 

## Staging Area : 
    a) git status : to see all the tracking, untracked and other files
    b) git add "filename" ||  : to start tracking file

## The local repo : 
    * from staging are we can move the code to the permanent local repo.
    a) git commit -m "initial commit"
    b) git log : to see all commit logs
    
## Git collaboration :( Going remote ) 
    * git remote add remote_name "url" : to add remote url 
    * git push <remote> <branch>
    * git pull <remote> <branch>
    

## Working on new feature : 
    * make new branch : 
    * git branch <branch_name>
    * git checkout <branch_name>
    * git checkout -b <branch_name> shortcut to create and switch to new branch.
    * git merge <with_merging_branch>
    


## Reverting the changes or going back to previous change 
* git revert <commit-hash-code> -m "message"

    

1) Okay so git and github : 
    1) to places one for collab and another for VCS 
    
    Steps : 
        1) Initialize the git 
        2) add the file( in staging area) 
        3) Commit the changes from staging area.
        4) The change is permanently cretad into a snapshot.
        5) Until we run git add it won't stage our changes for commit 
        6) once we run add it stages the chagnes and we can commit.
        7) git add . (doesnot starts the live tracking) it only tracks the changes you have made so far.
        8) Immediatly after git add . we run a commit to stage it 
    
# Merging we will study tomorrow.

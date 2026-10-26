# ultra-voilet 
* An extremely Fast all in one tool to manage python packages written in rust. 
* uv is 10 - 100 times faster then pip 
* It works in a parallel request i.e parallel downloading. 
* It makes a http range request to get a chunk of file i.e. metadata before downloading the actual package. 
* uv breaks the file into chunks and uses a parallel download to download the file so quickly. 




### commands 
```py

    uv init # initializes the project
    
    uv add package_name # if no venv creates one and adds the package
    # uv add ruff --adds ruff


    uv lock # prints the number of packages in the venv
    

    uvx package_name # to run package without installing like npx
    # e.g uvx pycowsay

    uv venv # to create venv

    uv sync # to download all the libraries in .venv

    uv venv --python 3.12.0 #to setup python with specific package 

    uv run script # e.g main:app
    uv add pcakge # e.g. uv add fastapi[standard]
    uv remove package # e.g. uv remove fastapi[standard]

```

### managing python 
```py
    uv python install
    uv python list 
    uv python find
    uv python pin #pin specific version of python
    uv python uninstall 
```


* Standard 
`uv [OPTIONS] <command>` 


### `env`
* env is like a node_module for python which contains all the run time libraries and third party libraries needed to build and run project. 
* if no local env project uses global python setup. 


###
* uv add package_name : 
    * First looks for package in global cache `if found adds that in project`, `if not found goes to pypi`.
    * Then downloads and saves it in the package module



### uv.lock 
* uv.lock records the eact version, sub version of dependencies and sub dependencies, hashes so you can download the exact setup hence it is reproducible.
* uv.lock is similar to package-lock.json


### why pip is not reprodicible 
* `pip freeze > requirement.txt` only freezes the overall dependencies, it doesn't add any sub dependencies. 
* It is additive, it only records when you add, it never deletes if you delete
* cannot resolve sub dependencies
* pip is python written and interpreted so slow than uv.


### pnpm and uv : 
* both of them they create a global cache of pacakge 
* when a particular repo installs something they both create a hardlink to global cache. 
* `hard-link` : pointer to a same inode that points to data in a disk 
* when requested package doesn't exists in cache it downloads from pypi for python and node-repository for js and saves it in global cache and establish a link to a global cache.


### Inode : 
* `Index-Node` is a datastrucutre that keeps the information about file.
* It is specific to unix system.
```js
    What Information is Stored in an Inode?
        An inode contains essential administrative properties of a file, including:
        File Type: Regular file, directory, symbolic link, or block device.
        Permissions: Read, write, and execute restrictions (rwx).
        Ownership: The User ID (UID) and Group ID (GID) of the file owner.
        File Size: The exact size of the file in bytes.
        Timestamps: When the file was last accessed, modified, or changed.
        Link Count: The number of hard links pointing to that inode.
        Data Block Pointers: Pointers to the exact locations on the storage drive where the file's contents are saved.
```


### uv and pnpm uses same inode to link 
* p1 -> inode1
* p2 -> inode2
* p3 -> inode3


### UV with pip 
* Imagine a situation where you are working with a lagacy system which uses a pip but you want a light weight and faster replced of pip wihout breaking project ?
* yes uv has got you covered 
* You can combine uv with pip like `uv pip install cowsay` here uv will intercept the pip install cowsay and do the needful for you without breaking the project. 
* It changes nothing no uv.lock not pyproject.toml etc 



### python wheel , sdist, eggs. 
* `python wheels` are pre compiled python libraries written in c or rust and can be downloaded on any ssystem from pypi.
* `pure python wheels` pure python wheels are libraries written in pure python code and can run on any os.
* `sdist` is a old version of python library. 
* `eggs` eggs are also older version of python libraries.
* `stored in` : /.venv/lib/python3.12/site-packges/


### js equivalent : 
* `.tgz` : tarballs for any os 
* `.node` : system specific compiled binaries 
* `stored in ` : /node_modules/
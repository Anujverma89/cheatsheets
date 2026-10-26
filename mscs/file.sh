whoami
#prints the user 
id
#prints the id
ls -la 
# who owns the resources
ps aux 
# all running process
htop
#all running process with visualization , top also gives same
chmod +x file.sh
#give executable permission to file
#change ownership : chown user:group resource 
# chmod ownergroupother filename
# chmod 700 filenmae gives full access to owner and no one anything else



# create user 
# sudo adduser jivem
# creates user assigns /home/jivem , /bin/bash

# passwords are stored in /etc/shadow
# groups are stored in /etc/group



# group add
# sudo groupdd groupname


# modify user 
# sudo usermod -aG groupname user


# assign resources through ownership
# sudo chown -R user:group resource 


# sudo chown -R anuj:dev-group /something
# this resource is owned by anuj and dev-group

#chmod rwx file x = executre, director x = traverse 
# 4 = read, 2 = write, execute = 1 can be 5, 7, 4, 2, 1, 3, 6 
#
#
#[Unit]
#Description=Jivem Backend
#After=network.target

#[Service]
#User=jivem
#Group=jivem
#WorkingDirectory=/opt/jivem/backend
#ExecStart=/opt/jivem/backend/.venv/bin/uvicorn app.main:app

#[Install]
#WantedBy=multi-user.target

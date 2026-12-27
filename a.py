import hashlib
import os
import pwd
from flask import Flask, url_for, render_template, request, redirect, flash

app = Flask(__name__)


@app.route('/' , methods=['GET', 'POST'])
def api():
    #open and increment i in file
    f = open("Config.conf", "r")
    i=int(f.read().split()[2])
    i+=1
    if i>=51:
        i=1
    f = open("Config.conf", "w")
    f.write("i : "+str(i+1))
    f.close()
    #set default filename
    filename="File_Not_Exist.wav"
    if request.method == 'POST':
        post_json = request.get_json()
        text=post_json.get("Text")
        path=post_json.get("Path")
        #hashing text
        hashed = str(hashlib.md5(text.encode()).hexdigest())+".wav"
        print("FIO/"+hashed)
        if os.path.exists("FIO/"+hashed):
            filename='File_'+str(i)+'.wav'
            #copying file
            if os.name == 'nt':  # Windows
                cmd = 'copy "FIO/'+hashed+'" "'+path+"/"+filename
            else:  # Unix/Linux
                cmd = 'cp "FIO/'+hashed+'" "'+path+'/'+filename
            os.system(cmd)
            #change owner 
            uid, gid=get_uid_gid_by_username("omilia")
            if uid is not None and gid is not None:
                os.chown(path, uid, gid)
    return { "File_Name" : filename }

#function for getting uid and gid
def get_uid_gid_by_username(username):
    try:
        user_info = pwd.getpwnam(username)
        uid = user_info.pw_uid  # UID of user
        gid = user_info.pw_gid  # GID of group
        return uid, gid
    except KeyError:
        print(f"User {username} not found.")
        return None, None

if __name__ == '__main__':
    app.run()

#app.run(host='0.0.0.0')
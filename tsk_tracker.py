import fire
import json

import datetime

class tsk_Tracker:

    def add_tsk(self,tsk1,status1,des1):
        try:
            with open("dta.json","r") as f:
                data=json.load(f)
        
        except(FileNotFoundError,json.JSONDecodeError):
            data=[]

        o_data=[x for x in data]

        #tsk=input("Enter the Task:")

        #status="inprogress"

        tsk=tsk1

        status=status1

        des=des1

        created_at=datetime.datetime.now().isoformat()

        if(len(o_data)>0):
            max_id=max(x["id"] for x in data)
            idd=max_id+1
        else:
            idd=1

        json_data={"id":idd,"Task":tsk,"status":status,"Description":des,"createdAt":created_at,"updatedAt":"None"}

        o_data.append(json_data)

        with open("dta.json","w") as f:
            json.dump(o_data,f,indent=4,sort_keys=True)

        print("Task Added Sucessfully")

    def del_task(self,id1):

        #t1=int(input("Enter id of the Task u want to delete:"))

        t1=id1

        with open("dta.json","r") as f:
            data=json.load(f)

        updated_data=[x for x in data if x.get("id")!=t1]

        with open("dta.json","w") as f1:
            json.dump(updated_data,f1,indent=4,sort_keys=True)

        print("Task Sucessfully Deleted")

    def updte_tasks(self,id1,txt1,des1):
        #t1=int(input("Enter id of the Task u want to Update:"))

        t1=id1
        txt=txt1
        des=des1

        with open("dta.json","r") as f:
            data=json.load(f)

        updated_data=[x for x in data if x.get("id")!=t1]

        dtt=[x for x in data if x.get("id")==t1]

        tss1=dtt[0]["status"]

        cat=dtt[0]["createdAt"]

        dte=datetime.datetime.now().isoformat()

        dt={"id":t1,"Task":txt,"status":tss1,"Description":des,"createdAt":cat,"updatedAt":dte}

        updated_data.append(dt)

        with open("dta.json","w") as f:
            json.dump(updated_data,f,indent=4,sort_keys=True)

        print("Task Sucessfully Updated")

    def mark_inprogress(self,id1):
        st=id1

        with open("dta.json","r") as f:
            data=json.load(f)

        updated_data=[x for x in data if x.get("id")!=st]

        dtt=[x for x in data if x.get("id")==st]

        tss=dtt[0]["Task"]
        cat=dtt[0]["createdAt"]
        upt=dtt[0]["updatedAt"]
        des=dtt[0]["Description"]

        dt={"id":st,"Task":tss,"status":"in-progress","Description":des,"createdAt":cat,"updatedAt":upt}

        updated_data.append(dt)

        with open("dta.json","w") as f:
            json.dump(updated_data,f,indent=4,sort_keys=True)

        print("Task Status Sucessfully Updated to in-progress")

    def mark_todo(self,id1):
        st=id1

        with open("dta.json","r") as f:
            data=json.load(f)

        updated_data=[x for x in data if x.get("id")!=st]

        dtt=[x for x in data if x.get("id")==st]

        tss=dtt[0]["Task"]
        cat=dtt[0]["createdAt"]
        upt=dtt[0]["updatedAt"]
        des=dtt[0]["Description"]

        dt={"id":st,"Task":tss,"status":"todo","Description":des,"createdAt":cat,"updatedAt":upt}

        updated_data.append(dt)

        with open("dta.json","w") as f:
            json.dump(updated_data,f,indent=4,sort_keys=True)

        print("Task Status Sucessfully Updated to todo")

    def mark_done(self,id1):
        st=id1

        with open("dta.json","r") as f:
            data=json.load(f)

        updated_data=[x for x in data if x.get("id")!=st]

        dtt=[x for x in data if x.get("id")==st]

        tss=dtt[0]["Task"]
        cat=dtt[0]["createdAt"]
        upt=dtt[0]["updatedAt"]
        des=dtt[0]["Description"]

        dt={"id":st,"Task":tss,"status":"done","Description":des,"createdAt":cat,"updatedAt":upt}

        updated_data.append(dt)

        with open("dta.json","w") as f:
            json.dump(updated_data,f,indent=4,sort_keys=True)

        print("Task Status Sucessfully Updated to Done")

        

    def dis_all(self):
        with open("dta.json","r") as f:
                data=json.load(f)

        print(json.dumps(data,indent=4,sort_keys=True))

    def dis_inprogress(self):
        with open("dta.json","r") as f:
                data=json.load(f)

        updated_data=[x for x in data if x.get("status")=="in-progress"]

        print(json.dumps(updated_data,indent=4,sort_keys=True))

    def dis_done(self):
        with open("dta.json","r") as f:
                data=json.load(f)

        updated_data=[x for x in data if x.get("status")=="done"]

        print(json.dumps(updated_data,indent=4,sort_keys=True))

    def dis_todo(self):
        with open("dta.json","r") as f:
                data=json.load(f)

        updated_data=[x for x in data if x.get("status")=="todo"]

        print(json.dumps(updated_data,indent=4,sort_keys=True))

    
if __name__=="__main__":
    fire.Fire(tsk_Tracker) 



    

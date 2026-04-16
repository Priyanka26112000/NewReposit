import json
data = {"first_name":"Priyanka","last_name":"yadav","marks":100}
file_name = "stu.json"
with open(file_name,"w") as file:
    json.dump(data,file,indent=4)
print("file written")
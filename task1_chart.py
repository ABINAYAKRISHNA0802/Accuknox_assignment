""" i used a free api for student data.It was fake data for test"""
import requests
import matplotlib.pyplot as plt
#ask data
url="https://jsonplaceholder.typicode.com/users"
headers={"User-Agent": "Mozilla/5.0"}
try:
    response=requests.get(url,headers=headers,timeout=20)
    users=response.json()
except:
    print("data not come from api")
    users=[]
    print("users count:",len(users))
#take name and score
names=[]
scores=[]
for user in users[:5]:
    names.append(user["name"].split()[0])
    scores.append(user["id"]*10+40)
#backup data if api fail
if len(scores)==0:
    print("use the backup data")
    names=["Ram","Priya","Arun","Divya","karthi"]
    scores=[50,60,70,80,90]
#find average
average=sum(scores)/len(scores)
print("names:",names)
print("scores:",scores)
print("average:",average)
#draw bar chart
plt.bar(names,scores,color="skyblue")
plt.title("students test scores")
plt.xlabel("students")
plt.ylabel("scores")
plt.axhline(average,color="red",linestyle="--",label=f"average:{average}")
plt.legend()
plt.show()
print("yes!chart is ready")
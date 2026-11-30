 # creating a dictionary of my profile
my_Profile = {
"Name": "Joy",
"Age":"20",
"City": "Nairobi",
"Hobby": "Doing Sound"
"Languages": Kiswahili", "English", "Kikuyu",
"Goal": "I want to remind myself Python",
}
for key, value in my_Profile.items():
    print(f"{key}: {value}")

#updating age  
my_Profile["Age"] +=1
print(f"/Updated age: {my_Profile['Age']}")   

#Create nested loops
my_scores ={
    "name":"Alex",
    "grades":{
        "Math": 72,
        "English": 89,
        "Science": 75,
        "History": 96   
    }
}

#looping every subject and score
print("/nMy Scores:")
for subject, score in my_scores["grades"].items():
    print(f"{subject}: {score}")

#printing the highest scored subject
print(f"/nHighest scoring subbject: Science({my_scores['grades']['English']})")    
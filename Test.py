scores = {"Raj" : 45, "Robi" : 30, "Chuck" : 100, "Qabir" : 90, "Jack" : 80}
score_check = input("Type the name of the student whose marks u want to see : ")
found_score = 0
if score_check == "Raj":
    found_score = scores["Raj"]
    print("The score of Raj is : ",found_score)
if score_check == "Robi":
    found_score = scores["Robi"]
    print("The score of Robi is : ",found_score)
if score_check == "Chuck":
    found_score = scores["Chuck"]
    print("The score of Chuck is : ",found_score)
if score_check == "Qabir":
    found_score = scores["Qabir"]
    print("The score of Raj is : ",found_score)
if score_check == "Jack":
    found_score = scores["Jack"]
    print("The score of Jack is : ",found_score)


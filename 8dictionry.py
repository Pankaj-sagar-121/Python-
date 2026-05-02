# Dis=ctionry kya hai =
#dictionry pythone ka data structure hai jisme data key : value pair me stor hota.
# Example student =


# # Dictionary curlly brackyts {}me likhi jati hai.
# student = {
#     "name": "pankaj sagar",
#     "age": 20,
#     "course": "B tech "
# }  


# print(student)








# # Question 2 value access  karna 
# student = {
#     "name": "pankaj sagar",
#      "age": 20,
#      "course": "B tech "
# }
# print(student["name"])





# # question 4 = new value add karna 
# student = {
#     "name": "pankaj sagar",
#     "age": "20",
    
    
# }
# student["marks"]= 90,
# student["cours"]= "btech"
# print(student)















# # question 5  =  value apdata karna 
# student  =  {
#     "name": "pankaj",
#     "age":  30,
# }
# student["age"] = 25
# print(student)












# #question 6 = Loop in dictionary
# student ={
#     "name": "pankaj",
#     "age": 55
# }
# print("ye keys print karega ")
# for i in student:
#     print(i)
# print("value print karna")    
    
# for i in student:
#     print(student[i])    










# # question 7 = important dictionary function 
# # 1 keys()
# student =  {
#     "name": "pankaj sagar",
#     "age": 20,
#     "course": "B tech "
    
# } 
# print(student.keys())







# # 2 values()
# student = {
#       "name": "pankaj sagar",
#       "age": 20,
#      "course": "B tech "
# }
# print(student.values())








# # # 3 items()
# student = {
#       "name": "pankaj sagar",
#       "age": 20,
#      "course": "B tech "
# }
# print(student.items())







# ## practice question 20
# # Question 1 ak dictionary banao jisme  data h
# x = {
#     "name": "Pankaj",
#     "age":  20,
#     "course":  "BCA"
# }
# print(x)







# # question 2  kebal name print karao 
# x = {"name":"Rahul","age":18}
# print(x["name"])
    







# # Question 3 = EK dictionary banao:
# x ={"city":"Delhi","state":"Haryana"}
# print(x["city"])










# # Question 4 = len() se total items print karo
# x = {"a":10,"b":20,"c":30}
# print(len(x))









# # question 5 =  ak distinary banao our foor loop se print karo.
# x = {
#     "name": "sagar",
#     "age": 50,
#     "marks": 98
#     }
# for i in x:
#     print(i)




# # ak dictionary banao our values print karo.
# x = {
#     "name": "sagar",
#     "age": 50,
#     "marks": 98
#     } 
# for i in x.values():
#     print(i)














# # qouetion 7 = keys our valu dono print 


# x = {
#     "name": "Pankaj",
#     "age": 20,
#     "marks": 90
# }

# for i in x:
#     print(i, x[i])
    
    
    
    
    
    
    
# # question 8 = value add karo 
# x = {
#     "name": "Pankaj",
#     "age": 20,
#     "marks": 90
# }    
# x["course"]= "b tech"
# print(x)








# # question 9 ak value  change karo 

# x = {
#     "name": "Pankaj",
#     "age": 20,
#     "marks": 90
# }    
# x["age"]= 24
# print(x)






# # question 10 ak dictionary banao our us ke items print karo 
# # question 8 = value add karo 
# x = {
#     "name": "Pankaj",
#     "age": 20,
#     "marks": 90
# }    
# x["course"]= "b tech"
# print(x.items(i))











#Question 11  ak dictionery banao jis ka sum nukalaoo 
x ={
    "x": 10,
    "y": 20,
    "c": 20
}
print(sum(x.values()))

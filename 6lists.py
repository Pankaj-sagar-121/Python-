# x = ["apple","mango","papaya"]
# print(x)










# #append()  koi bhi eliment add karne ke liye 
# students = ["amit","pankaj","prince","tata"]
# students.append("jokaer")
# print(students)







##insert()    specfic emloment add karne ke liye 
# number  = [10,20,30,40]
# number.insert(1,22)
# print(number)









# # remove()  list se kisi elimnet delet karne ke liye 
# number = [20,30,60,40]
# number.remove(10)
# print(number )









# #pop() kisi bhi specic emliment dele karne ke liye 
# number = [10,20,30,22]
# number.pop(2)
# print(number)






# # lin()list me total item add karne ke liye 
# number = [10,20,30,40,50]
# print(len(number))







#practice question 1 se 20  tak 

#ak list banao jisme 5 number ho our us list ko parint karo
# number  = [10,20,30,40,50 ]
# print(number)




# # 2 ak list banao jiseme first number print karo
# number  = [10,20,30,40,50 ]
# print(number[0])



# # 3 last print karo 
# number  = [10,20,30,40,50 ]
# print(number[4])




# 4 ak list banao our ak naya nummber lao 
# number  = [10,20,30,40,50 ]
# number.append(100)
# print(number)





# #  5  ak list banao our us me total elimnt count karo .
# number  = [10,20,30,40,50 ]
# print(len(number))









# # 6 ak list banao our us ke index 1 pe elimnt addd karo 
# number  = [10,20,30,40,50 ]
# number.insert(1,55)
# print(number)







# 7 ak list banao our us me 3 fruits ho our remove() use kar ke ak elemnt delet karo 
# fruits = ["banana","mango","gripes"]
# fruits.remove("banana")
# print(fruits)
 
 
 
 
 
 
 # 8 ak list banao our pop use kar ke last elmnet delet karo 
# fruits = ["banana","mango","gripes"]
# fruits.pop(2)
# print(fruits)
  
  
  
  
  
  
# 9 index 2 ka elimnet print karo
# x = [1,2,3,4,5,6]
# print(x[2])   






# # 10 ak list banao jisme 5 number ho our fo loop se number print kar 
# x = [1,2,3,4,5,6]
# for i in x:
#     print(i)








# 11 ak list banao our jisme number ho our sab numbar ka sum nikalo 


# x = [1,2,3,4,5,6]
# print(sum(x))







# # 12 ak list banai our largest number find karo 
# x = [1,2,3,4,5,6]
# print(max(x))






# # 13 ak list banai our samallest  number find karo 
# x = [1,2,3,4,5,6]
# print(min(x))









# # 14 ak list banao our number ko reverse order prient karo 

# x = [1,2,3,4,5,6]
# for i in range(len(x)-1,-1,-1):
#     print(i)







# # 15 ak list banao our sirf even number print karo 

# x = [1,2,3,4,5,6]
# for i in x:
    
#      if i%2==0:
#          print(i)
  






# # 16 ak list banao our odd number print karo 
# x = [ 1,2,3,6,5,4,7,8,9,5,6,2,36,2,3,25,6,5,65,6]
# for i in x:
#     if i%2!=0:
#         print(i)









# # 17 aj list banao our total even number count karo 
# x = [ 1,2,3,6,5,4,7,8,9,5,6,2,36,2,3,25,6,5,65,6]
# count = 0
# for i in x:
#     if i%2==0:
#         count += 1
# print(count )










# # 18 aj list banao our total odd number count karo 
# x = [ 1,2,3,6,5,4,7,8,9,5,6,2,36,2,3,25,6,5,65,6]
# count = 0
# for i in x:
#     if i%2!=0:
#         count += 1
# print(count )












# # 19 ak list banao our number ka average print karo 
# x = [ 1,2,3,6,5,4,7,8,9,5,6,2,36,2,3,25,6,5,65,6]
# avg = sum(x)/len(x)
# print(avg)










# 20 user se 5 number input lo unhe list me stire karo fir fist print karo 

x =  int(input("enter 1 st number = "))
y = int (input ("enter 2nd number = "))
z = int(input("enter 3rd number ="))
a = int(input("enter last number = "))
list =[x,y,z,a] 
print(list) 
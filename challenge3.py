import random
c_sc=0
y_sc=0
print("Let's Play Stone Paper Scissors")
print("\n1.Stone\n2.Paper\n3.Scissors\n*********** ")
while 1:

       a=int(input("Enter Your Choice:(1-3):"))
       select=['Stone','Paper','Scissors']
       b=random.choice(select)
       print("Computer Selection:",b)
       print("Your Selection:",select[a-1])
       if b==select[a-1]:
             print("Draw")
       elif b=="Stone":
           if select[a-1]=="Paper":
               y_sc+=1
           else:
               c_sc+=1
       elif b=="Paper":
           if select[a-1]=="Scissors":
               y_sc+=1
           else:
               c_sc+=1
       else:
           if select[a-1]=="Stone":
               y_sc+=1
           else:
               c_sc+=1
       print(f"Your score is: {y_sc} \n Computer score is:  {c_sc}")
       ch=input("Do you want to continue(y/n):")
       if ch=='y':
           continue
       elif ch=='n':
           break
       else:
           print("wrong choice")
           break

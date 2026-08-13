
print(f"===== PHONE BOOK =====\n1.Add contact\n2.Show contacts\n3.Search contact\n4.Delete contact\n5.Exit")
contacts={}
while True:
  user=int(input('Choose an option :' ))
  if user == 1 :
    print('Add contact')
   
    while True:
     user_name = input('Enter name : ')
     user_phone=input('Enter phone number : ')

     contacts[user_name]=user_phone
     print(contacts)
     user=input('if u want to quit type "Quit" ')
     if user == "Quit" :
       break

    
  elif user == 2 :
   print('Show contacts')
   print("===== CONTACTS =====")

   for key , value in contacts.items():
     print(f'{key} : {value}')


  elif user == 3 :
    print('Search contact')
    user_search=input('type your contanct name : ')

    if user_search in contacts:
     print(f'found\n{user_search} : {contacts[user_search]}')
   
    else:
       print('user dose not exist')


  elif user == 4 :
    print('Delete contact')
    user_delete=input('which contanct do you want to delete : ')

    if user_delete in contacts:
     contacts.pop(user_delete)
     print(f'{user_delete} deleted')
     print(contacts)
    else:
      print('this contact dose not exist')


  elif user == 5:
    print('Exit')
  else:
    print('please enter a numbert from the menu')




# # stage 2
# contacts={}
# while True:
#   user_name = input('Enter name : ')
#   user_phone=input('Enter phone number : ')

#   contacts[user_name]=user_phone
#   print(contacts)
#   user=input('if u want to quit type "Quit" ')
#   if user == "Quit" :
#       break

# # #stage 3 

# # print("===== CONTACTS =====")

# # for key , value in contacts.items():
# #    print(f'{key} : {value}')



# #stage 4 
# user_search=input('type your contanct name : ')

# if user_search in contacts:
#    print(f'found\n{user_search} : {contacts[user_search]}')
   
# else:
#    print('user dose not exist')

# stage 5 

# user_delete=input('which contanct do you want to delete : ')

# if user_delete in contacts:
#    contacts.pop(user_delete)
#    print(f'{user_delete} deleted')
#    print(contacts)
# else:
#    print('this contact dose not exist')

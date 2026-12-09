users = ('ali , "vali' , 'sardor' , 'jasur' , 'azizbek')

new_users = ()
for user in users:
    new_users += (user.title(),)

print(new_users)

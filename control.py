from model import user 
from view import Userview

if__name__ == "__main__":
   
   name = input("digite o nome: ")
   Email = input("digite o e-mail: ")


  user = User(name, email)
 

 view = UserView()
 view.show_user(user)
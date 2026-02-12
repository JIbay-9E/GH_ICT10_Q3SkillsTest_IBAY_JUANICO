from pyscript import display
from js import document

def you_the_real_67(e):
    username = document.getElementById("username").value
    password = document.getElementById("password").value
    
   
    give_me_number = any(char.isdigit() for char in password)
    
   
    im_at_my_limit_smh = len(password) > 12
    
    if not give_me_number:
        display("Password must contain at least one number", target="output")
    elif im_at_my_limit_smh:
        display("Password cannot exceed 12 characters", target="output")
    else:
        display(f"Eyyy you made an account welcome {username}", target="output")
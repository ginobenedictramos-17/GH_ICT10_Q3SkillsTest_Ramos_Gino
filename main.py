from pyscript import display, document
#I consulted AI for elif line 13-14
def check_password (e):
    document.getElementById("output").innerHTML = ' '

    password = document.getElementById('pword').value
    if password.isdigit():
            display(f'password must contain at least one letter.', target='output')

    elif password.isalpha():
         display(f'password must contain at least one number', target='output')   

    elif len(password.strip()) < 10:   
                display(f'password must be at least 10 characters', target='output')     
            
    else:
            display(f'valid password', target='output')
   
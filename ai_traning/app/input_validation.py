def validate_email(email: str) -> bool:
    if email.count("@") != 1:
        return False
    
    name, domain = email.split("@")
    if len(name) < 3 or len(name) > 13:
        print("Invalid email- name too long or short")
        return False
    
    # checks first & last of name if valid
    if not name[0].isalnum() or not name[-1].isalnum():
        print("Invalid email - first or last letter of name is not alnum")
        return False
    
    #validates domain name
    last_dot_index = domain.rfind(".")
    if last_dot_index == -1:
        print("Invalid email - no '.'")
        return False
    
    domain_name = domain[:last_dot_index]
    
    # if no domain name
    if len(domain_name) < 1:
        print("Invalid email - no domain name")
        return False
    
    # if starts with '.' or ends with '.'
    if domain_name[0] == "." or domain_name[-1] == ".":
        print("Invalid email - can't start or end with '.'")
        return False
    
    # if domain name starts with not letter
    if not domain_name[0].isalpha():
        print("Invalid email - domain must begin with a letter")
        return False
    
    # if domain name contains only letter or '.'
    for letter in domain_name:
        if not (letter.isalpha() or letter == "."):
            print("Invalid email - only letters and '.' valid")
            return False
        
    if ".." in domain_name:
        print("Invalid email - cant have '..' in domain name")
        return False
    
    # validates domain end includes '.'
    domain_end = domain[last_dot_index:]
    if not domain_end.startswith(".") or len(domain_end) < 3 or not domain_end[1:].isalpha(): # requires at least 2 letters after '.'
        print(f"Invalid email - '{domain_end}' not valid a end to address")
        return False
    
    print("- Valid email!")
    return True

def validate_username(username: str) -> bool:
    if len(username) < 3 or len(username) > 13:
        print("Invalid username - reson: length")
        return False
    if not username.isalnum():
        print("Invalid username - can only contain letters and numers")
        return False

    return True

def validate_password(password: str) -> bool:
    contains_lower = False
    contains_upper = False
    contains_number = False
    contains_special = False
    
    if len(password) < 8:
        print("Invalid password - too short")
        return False
    
    for i in password:
        if i.islower():
            contains_lower = True
        elif i.isupper():
            contains_upper = True
        elif i.isdigit():
            contains_number = True
        elif not i.isalnum():
            contains_special = True
    
    if not (contains_lower and contains_upper and contains_number and contains_special):
        if contains_lower == False:
            print("Invalid password - needs lowercase")
        if contains_upper == False:
            print("Invalid password - needs uppercase")
        if contains_number == False:
            print("Invalid password - needs number")
        if contains_special == False:
            print("Invalid password - need special character")
        
        return False
    else:
        return True
    
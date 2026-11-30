def is_valid_email(email):

    # Check if email empty

    if not isinstance(email, str) or email == "":
        return false

    # check spaces

    if any (char.isspace()for char in email):
    return false

    # check symbol

    if email.count("@") !=1 :
        return false

       # split email into two parts

       username, domain = email.split("@")

       # check username 

       if username == "":
        return false

        # check domain 

       if domain == "":
        return false

        # check domain dot 

       if "." not  in domain :
        return false

        # check username dots
        if username.startwith (".") or username.endswith("."):
            return false


            if ".." in username:
                return false

            if ("..") in domain:
                return false

            # check domain label 
            label = domain.split(".")
            for lable in lables:
                if label == "":
                    return false
                if lable.startwith("_") or label.endswith ("_"):
                    return false 

        # check allowed characters 

        allowed = 
        (
           "abcdefghijklmnopqrstuvwxyz"
           "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
           "0123456789._%+-"
    
        )

        for char in username:
            if char not in allowed:
                return false

       
         # check  domain_allowed characters 
        
        domain_allowed = 
        (
           "abcdefghijklmnopqrstuvwxyz"
           "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
           "0123456789.-"
    
        )

        for char in domain:
            if char not in domain_allowed:
                return false


        return true  



        


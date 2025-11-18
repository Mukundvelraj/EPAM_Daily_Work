"""In an admin panel system, only users with the role "admin" should be allowed to 
access certain functions. 
Create a decorator check_permission(role) that verifies if the current user has 
permission before executing the function. """

def check_permission(required_role):
    def decorator(function):
        def wrapper(user_role):
            if user_role == required_role:
                print(f"Access granted to {function.__name__} Dashborad for role: {user_role}") 
                return function(user_role) 
            else: 
                print(f"Access denied for role:{user_role} — Requires: {required_role}") 
        return wrapper 
    return decorator 
    
@check_permission("admin") 
def rename_user(user_role):
    print("User name changed successfully!") 
@check_permission("admin") 
def admin_access(user_role):
    print("Welcome to the Admin Dashboard!") 

rename_user("admin")  
rename_user("guest") 

admin_access("editor") 
admin_access("admin")
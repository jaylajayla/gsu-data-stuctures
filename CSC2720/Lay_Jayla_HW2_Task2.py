import hashlib

#Initialize hash table
passwords = {}

def save_password(username, password):
    #Check if username already exists
    if username in passwords:
        return f"Error: Username '{username}' is already taken."
    
    #Hash the password using SHA-256
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    
    #Store the hashed password in the dictionary
    passwords[username] = hashed_password
    return f'Password saved for user: {username}'


def compare_password(username, password):
    if username not in passwords: 
        return "Error: Username 'user3' not found."
    
    #Hash the password using SHA-256
    hashed_input = hashlib.sha256(password.encode()).hexdigest()
    if hashed_input == passwords[username]:
        return 'True (correct password)'
    else:
        return 'False (incorrect password)'
    

def change_password(username, current_password, new_password):
    if username not in passwords:
        return False
    
    #Verify current password
    hashed_input = hashlib.sha256(current_password.encode()).hexdigest()
    if hashed_input != passwords[username]:
        return False
    
    #Hash new password and update dictionary
    hashed_new = hashlib.sha256(new_password.encode()).hexdigest()
    passwords[username] = hashed_new
    return hashed_new

    
print(save_password('user1', 'mypassword123'))
print(save_password('user1', 'newpassword456'))
print(save_password('user2', 'securepassword456'))
print(compare_password('user1', 'mypassword123'))
print(compare_password('user1', 'wrongpassword'))
print(compare_password('user3', 'any_password'))

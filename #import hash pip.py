#import hash pip
import hashlib

#target hash to crack 
target_hash = "target"  # Example: MD5 hash for "hello"

 for i in range(0,100000):
    #convert i to string
    password = str(i).zfill(5)  # Pad with zeros to ensure 5 digits
    #hash the password using md5
    hashed_password = hashlib.md5(password.encode()).hexdigest()
    #compare the hashed password with the target hash
    if hashed_password == target_hash:
        print(f"Password found: {password}")
        break
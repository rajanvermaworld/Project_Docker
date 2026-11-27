from werkzeug.security import generate_password_hash, check_password_hash

def hash_password(password):

    hashed_password = generate_password_hash(password)
    return hashed_password

sample_password = "TestPassword"
hashed = hash_password(sample_password)
result = check_password_hash(hashed, sample_password)
print(f"hashed password is : {hashed} and the result is \n : {result}")
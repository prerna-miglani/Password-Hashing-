
import hashlib

password = input("Enter your password: ")

hash_object = hashlib.sha256(password.encode())

hash_value = hash_object.hexdigest()

print("\nOriginal Password:", password)
print("SHA-256 Hash:", hash_value)

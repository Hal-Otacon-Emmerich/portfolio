from getpass import getpass
from security import hash_password

password = getpass("Password: ")
print(hash_password(password))

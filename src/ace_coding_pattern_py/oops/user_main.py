from src.ace_coding_pattern_py.oops.basic_classes.Users import Users

user1 = Users("vsaxena1","saxena.varun@icloud.com","Honey@123")
user2 = Users("vsaxena2", "saxena.varun@icloud.com", "Honey@123")

if __name__ == "__main__":
    print(user1.username)
    print(user2.username)
    user1.username = "vsaxena12"
    print(user1.username)
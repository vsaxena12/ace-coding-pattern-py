class Users:
    def __init__(self, username, email, password):
        self.__username = username
        self._email = email
        self._password = password

    @property
    def username(self):
        return self.__username

    @property
    def email(self):
        return self._email

    @property
    def password(self):
        return self._password

    @username.setter
    def username(self, username):
        self.__username = username

    @email.setter
    def email(self, email):
        self._email = email

    @password.setter
    def password(self, password):
        self._password = password

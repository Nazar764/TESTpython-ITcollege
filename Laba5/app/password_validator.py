class PasswordValidator:
    MIN_LENGTH = 8
    SPECIAL = "!@#$%&*?"

    def has_min_length(self, password: str) -> bool:
        return len(password) >= self.MIN_LENGTH

    def has_uppercase(self, password: str) -> bool:
        for char in password:
            if char.isupper():
                return True
        return False

    def has_digit(self, password: str) -> bool:
        for char in password:
            if char.isdigit():
                return True
        return False

    def has_special(self, password: str) -> bool:
        for char in password:
            if char in self.SPECIAL:
                return True
        return False

    def is_valid(self, password: str) -> bool:
        if not isinstance(password, str):
            raise TypeError("Password must be a string")
        return (
            self.has_min_length(password)
            and self.has_uppercase(password)
            and self.has_digit(password)
            and self.has_special(password)
        )

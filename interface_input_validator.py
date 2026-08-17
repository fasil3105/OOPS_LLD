from abc import ABC, abstractmethod

class Validator(ABC):
    @abstractmethod
    def validate(self, text : str):
        pass

class EmailValidator(Validator):

    def validate(self, text : str):
        return "Email Validator" if "@" in text and "." in text else "Input entered is not a email"

class PasswordValidator(Validator):
    min_length = 8
    def validate(self, text : str):
        uppercase = False
        lowercase = False
        num = False
        #pattern = r"[^\w\s]"
        special_char = False
        for char in text:
            if char.isupper():
                uppercase = True
            if char.islower():
                lowercase = True
            if char.isdigit():
                num = True
            if not char.isalnum() and not char.isspace():
                special_char = True
            if uppercase and lowercase and num and special_char:
                break

        if uppercase and lowercase and num and special_char and len(text) >= self.min_length:
            return "Password meets all requirments" 
        else: 
            return "Password must contain at least one uppercase letter, one lowercase letter, one digit, and one special character."

        
            

class RegisterService():

    def __init__(self,validator : Validator):
        self.validator =  validator

    def register(self, text :str):
        validated_text = self.validator.validate(text)
        print(validated_text)



if __name__ == "__main__":

    reg_service1 = RegisterService(EmailValidator())
    reg_service1.register("fasiljj11@gmail.com")

    reg_service2 = RegisterService(PasswordValidator())
    reg_service2.register("Fasil31")
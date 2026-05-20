class DataValidator:
    def __init__(self):
        self.errors = []


    def validate_email(self, mail):
        if '@' not in mail:
            self.errors.append(f"Invalid email: {mail}")  
            return False
        return True
    
    def validate_age(self, age):
        if age < 0 or age > 120:
            self.errors.append(f"Invalid age: {age}")  
            return False
        return True
    
    def get_errors(self):
        return self.errors
    
validator = DataValidator()
validator.validate_email(mail = "testexample.com")
validator.validate_age(150)
validator.validate_email("another-bad-email")

print(validator.get_errors())

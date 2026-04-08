# Example of Python mixins - reusable classes that provide specific functionality
# Mixins are used via multiple inheritance to add behavior to classes

class LoggerMixin:
    """Mixin that adds logging functionality to any class."""
    def log(self, message):
        print(f"[LOG] {self.__class__.__name__}: {message}")

class SerializerMixin:
    """Mixin that adds serialization functionality."""
    def to_dict(self):
        """Convert object attributes to a dictionary."""
        return {key: value for key, value in self.__dict__.items() if not key.startswith('_')}

    def to_json(self):
        """Convert to JSON string (simplified example)."""
        import json
        return json.dumps(self.to_dict())

class ValidatorMixin:
    """Mixin that adds validation functionality."""
    def validate(self):
        """Basic validation - can be overridden."""
        required_attrs = getattr(self, '_required_attrs', [])
        for attr in required_attrs:
            if not hasattr(self, attr) or getattr(self, attr) is None:
                raise ValueError(f"Required attribute '{attr}' is missing or None")
        return True

# Example usage: Combining mixins with a base class

class Person:
    """Base class for a person."""
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Using mixins to extend functionality
class LoggedPerson(Person, LoggerMixin):
    """Person with logging capability."""
    pass

class SerializablePerson(Person, SerializerMixin):
    """Person with serialization capability."""
    pass

class ValidatedPerson(Person, ValidatorMixin):
    """Person with validation capability."""
    _required_attrs = ['name', 'age']

class FullFeaturedPerson(Person, LoggerMixin, SerializerMixin, ValidatorMixin):
    """Person with all mixin functionalities."""
    _required_attrs = ['name', 'age']

# Demo usage
if __name__ == "__main__":
    # Basic person
    person = Person("Alice", 30)
    print(f"Basic person: {person.name}, {person.age}")

    # Person with logging
    logged_person = LoggedPerson("Bob", 25)
    logged_person.log("Created successfully")

    # Person with serialization
    serial_person = SerializablePerson("Charlie", 35)
    print(f"Serialized: {serial_person.to_dict()}")
    print(f"JSON: {serial_person.to_json()}")

    # Person with validation
    try:
        valid_person = ValidatedPerson("Diana", 28)
        valid_person.validate()
        print("Validation passed")
    except ValueError as e:
        print(f"Validation failed: {e}")

    # Full featured person
    full_person = FullFeaturedPerson("Eve", 32)
    full_person.log("About to serialize")
    print(f"Full person dict: {full_person.to_dict()}")
    full_person.validate()
    print("All validations and operations successful")
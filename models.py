
# ==========================================
# CLASSES FOR THE BOOK TRACKER
# ==========================================


# CUSTOM EXCEPTION CLASS
# Inheritance: TrackerError inherits from Python's built-in Exception class.
# This allows us to create our own error messages.
class TrackerError(Exception):
    pass


# ITEM CLASS
# Represents a single book.
class Item:

    # CONSTRUCTOR (__init__)
    # Called automatically when creating an Item object.
    #  Fetch item data (title, price, availability)
    def __init__(self, title, price, availability):

        # Validate the book title.
        if title.strip() == "":
            raise TrackerError("Title cannot be empty")

        self.title = title.strip()
        self.price = price
        self.availability = availability

    # ENCAPSULATION
    # @property acts as a getter.
    # It allows us to access the private price attribute.
    @property
    def price(self):
        return self.__price

    # ENCAPSULATION
    # @price.setter acts as a setter.
    # It controls how the private price attribute is modified.
    @price.setter
    def price(self, value):

        # Convert the price into a float.
        try:
            value = float(value)
        except (ValueError, TypeError):
            raise TrackerError("Price must be a numeric value")

        # Validate that the price is not negative.
        if not value >= 0:
            raise TrackerError("Price cannot be a negative value")

        # Private attribute (double underscore).
        self.__price = value

    # OPERATOR OVERLOADING
    # __eq__ changes how the == operator works for Item objects.
    # Two books are considered equal if their titles are the same.
    # __init__ plus at least 2 others, e.g. __str__, __len__, __eq__
    def __eq__(self, other):

        # Check whether the other object is an Item.
        if not isinstance(other, Item):
            return False

        return self.title.lower() == other.title.lower()

    # METHOD OVERRIDING
    # __str__ changes how an Item object is displayed as a string.
    # For example: print(book)
    def __str__(self):
        return f"{self.title} | GBP {self.price:.2f} | {self.availability}"


# INVENTORY CLASS
# Manages a collection of books.
class Inventory:

    # CONSTRUCTOR
    def __init__(self):

        # Each Inventory object has its own list of books.
        self.items = []

    # FIND METHOD
    # Finds a book using its exact title.
    def find(self, title):

        for item in self.items:
            if item.title.lower() == title.strip().lower():
                return item

        return None

    # ADD METHOD
    # Adds a book to the inventory.
    def add(self, item):

        # Check whether the book already exists.
        # Uses Item's __eq__ method to compare books.
        if item in self.items:
            raise TrackerError("Book is already in the list")

        self.items.append(item)

    # SEARCH METHOD
    # Searches books using a partial title.
    def search(self, word):

        results = []

        for item in self.items:
            if word.lower() in item.title.lower():
                results.append(item)

        return results

    # SPECIAL METHOD
    # __len__ allows us to use len(inventory).
    def __len__(self):
        return len(self.items)

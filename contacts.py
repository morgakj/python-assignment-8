"""
TASK: Create a ContactBook class.

Requirements:
1. Store contacts in a dictionary (name → phone number).
2. Provide a method to add new contacts.
3. Provide a method to delete contacts.
4. Provide a method to search for a contact by name.
5. Provide a method to show all contacts.

Example Usage:
    book = ContactBook()
    book.add_contact("Alice", "08012345678")
    print(book.search_contact("Alice"))  # "08012345678"
"""
class ContactBook:
    def __init__(self):
        self.contacts ={}
    def add_contact(self,name, number):
        self.contacts[name] =number
        return f"new contact {name} was added succesfully"
    def delete_contact(self,name):
        if name in self.contacts:
            self.contacts.pop(name)
            return f"{name}  contact was deleted successfully"
        else:
            return f"{name} does not exist"
    def search_contact(self, name):
        if name in self.contacts:
            return self.contacts[name]
        else:
            return f"{name} not found"
    def show_contacts(self):
        return self.contacts
book = ContactBook()
book.add_contact("Alice", "08012345678")
book.add_contact("James", "09012345678")
book.add_contact("Justice", "090455345678")

print(book.search_contact("Alice"))  
print(book.search_contact("morgak"))   
print(book.delete_contact("James")) 
print(book.delete_contact("morgak"))   
print(book.show_contacts())

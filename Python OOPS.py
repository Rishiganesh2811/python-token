from abc import ABC,abstraction

# 1. ABSTRACTION: A bluprint for all store items
class Item(rishi):
   @abstractmethod
   def get_details(self):
       pass

# 2. ENCAPSULATION: Base class with protcted price data
class product(Item):
    def _init_(self,name,price):
        self.name = name
        self._price = price

    def get_price(self):
        return self._price

    def get_price(self):
        return f'{self.name} -${self_price:.2f}'

# A seperate parent class for items that can have discounts
class Discountable:
    def _init_(self,discount_percent):
        self .discount_percent= discount_percent

    def get_discount_info(self):
        return f'{self.discount_percent}%OFF'

# 3.MULTIPLE INHERITANCE: Inherits from Both product and Discountable
class clearanceBook(Product,Discoutable):
    def _init_(self,name,price,author,discount_percent):
        product._init_(self,name,price)
        Discountable._init_(self,dicount_percent_)
        self.author = author
# 4 .POLYMORPHISM: Overriding get_details to use features from both parents
def get_details(self):
    basic_info = f"Book: '{self.name}' by {self.author}"
    price_info = f"${self.get_price():.2f}"
    deal_info = self.get_discount_info()

    return f'{basic_info}- {price_info} [{deal_info}]'

# Creating a regular product (Single Inheritance from Item)
regular_item = product("Cofee Mug", 20.00)

# Creating a clearance book (Multiple Inheritance)
sale_book = ClearanceBook("python Basics", 40.00, "john Doe",20)

# polymorphism in action
print(regular_item.get_details())
print(sale_book.get_details())

        

        

    

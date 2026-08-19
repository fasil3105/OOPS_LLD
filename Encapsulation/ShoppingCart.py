class ShoppingCart():
    
    def __init__(self):
        self._cart_items = {}
        self._isCheckedOut = False
        self._discount = False
        self._discount_amount = 0
        self._discounted_price = 0
    def addItem(self,name: str,price:float):
        
        if not self._isCheckedOut:
            self._cart_items[name] = price
        else:
            print("Cart already checked out")
        
        
    def get_cart_items(self):
        return self._cart_items.copy() 


    def applyDiscount(self, code:str):

        if self._isCheckedOut:
            print("Cart already checked out")

        elif code == "SAVE10" :
            self._discount = True
            
        
        

    def get_Total(self):

        self.total = 0
        for value in self._cart_items:
            self.total += self._cart_items.get(value)
        
        if self._discount:
            self._discount_amount = self.total / 10
            self._discounted_price = self.total - self._discount_amount
            return self._discounted_price
        else: 
            return self.total

    def checkedout(self):

        if len(self._cart_items) > 0:   
            self._isCheckedOut = True

        return {"msg" : "Cart is Checked Out",
                "Total_amount" : self.total,
                "Discount" : self._discount_amount if self._discount_amount else 0,
                "Final_Price" : self._discounted_price if self._discounted_price else self.total }

if __name__ == "__main__":

    cart2 = ShoppingCart()
    cart2.addItem("Shoe",925.00)
    cart2.addItem("Football",1000.00)
    print(cart2.get_cart_items())

    cart2.applyDiscount("SAVE")
    print(cart2.get_Total())
    print(cart2.checkedout())
    cart2.addItem("Mouse",125.00)
    # cart2.applyDiscount("SAVE10")
    # print(cart2.get_cart_items())


    
    
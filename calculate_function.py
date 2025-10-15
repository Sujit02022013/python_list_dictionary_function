# This function calculates the sum of two numbers
def calculate_total(price, quantity, discount=0):
    """
    parameters:
    price (float): The price of a single item
    quantity (int): The number of items
    discount (float, optional): The discount to apply. Defaults to 0.
    returns:
    float: The total cost after applying the discount
    """
    total = price * quantity
    discount_amount = total * (discount / 100)
    final_price = total - discount_amount
    return final_price
# Test the function
result = calculate_total(100, 2,10)
print(result)


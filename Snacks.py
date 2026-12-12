snack_name = "chips"
price = 1.50
quantity = 10
is_available = True
print("snack:", snack_name)
print("price: $", price)
print("In Stock:", quantity)
print("available?", is_available)

print(type(snack_name))
print(type(price))
print(type(quantity))
print(type(is_available))

total = price * quantity
print("total value: $", total)
print("sale price: $", price - 0.25)
print("double stock:", quantity * 2)

print("is price under $2?", price < 2)
print("more than 5 in stock?", quantity > 5)
print("is price exactly $1.50?", price == 1.50)

shop_name = "Quick" + " " + "Bites"
print("shop name:", shop_name)
print("letters in snack name:", len(snack_name))
print("fist letter:", snack_name[0])

a="Red"

b="Blue"

print("before swapping")

print("a=",a)

print("b=",b)

a,b=b,a

print("after swapping")

print("a=",a)

print("b=",b)
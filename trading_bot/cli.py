from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_side, validate_order_type

symbol = input("Enter Symbol (BTCUSDT): ").upper()
side = input("Enter Side (BUY/SELL): ").upper()
order_type = input("Enter Order Type (MARKET/LIMIT): ").upper()

if not validate_side(side):
    print("Invalid Side")
    exit()

if not validate_order_type(order_type):
    print("Invalid Order Type")
    exit()

quantity = float(input("Enter Quantity: "))

try:
    if order_type == "MARKET":
        result = place_market_order(symbol, side, quantity)

    else:
        price = float(input("Enter Price: "))
        result = place_limit_order(symbol, side, quantity, price)

    print("\nOrder Placed Successfully")
    print(result)

except Exception as e:
    print("Error:", e)
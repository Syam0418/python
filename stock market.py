prices = []

print("\n=========== ADVANCED STOCK PRICE ANALYZER ========")

while True:
    try:
        n = int(input("Enter number of days: "))
        if n > 0:
            break
        print("Please enter a positive number of days.")
    except ValueError:
        print("Invalid input. Please enter a whole number.")

for day in range(1, n + 1):
    while True:
        try:
            price = float(input(f"Enter price for Day {day}: "))
            if price >= 0:
                prices.append(price)
                break
            print("Price cannot be negative. Please enter a valid price.")
        except ValueError:
            print("Invalid price. Please enter a numeric value.")

print("\nPrices entered:", prices)

highest = max(prices)
lowest = min(prices)
average = sum(prices) / len(prices)

first_price = prices[0]
last_price = prices[-1]
net_change = last_price - first_price
percent_change = (net_change / first_price) * 100 if first_price != 0 else 0

changes = []
up_days = 0
down_days = 0
no_change_days = 0

print("\nDaily Changes:")
for i in range(1, len(prices)):
    change = prices[i] - prices[i - 1]
    changes.append(change)

    if change > 0:
        up_days += 1
        print(f"Day {i} to Day {i + 1}: increased by {change:.2f}")
    elif change < 0:
        down_days += 1
        print(f"Day {i} to Day {i + 1}: decreased by {change:.2f}")
    else:
        no_change_days += 1
        print(f"Day {i} to Day {i + 1}: no change")

avg_daily_change = sum(changes) / len(changes) if changes else 0
volatility = sum(abs(change - avg_daily_change) for change in changes) / len(changes) if changes else 0

best_day = prices.index(highest) + 1
worst_day = prices.index(lowest) + 1

print("\n=== MARKET SUMMARY ===")
print(f"Highest price: {highest:.2f} (Day {best_day})")
print(f"Lowest price: {lowest:.2f} (Day {worst_day})")
print(f"Average price: {average:.2f}")
print(f"Net change from Day 1 to Day {n}: {net_change:.2f}")
print(f"Percentage change: {percent_change:.2f}%")
print(f"Average daily change: {avg_daily_change:.2f}")
print(f"Days with increase: {up_days}")
print(f"Days with decrease: {down_days}")
print(f"Days with no change: {no_change_days}")
print(f"Volatility measure: {volatility:.2f}")

if net_change > 0:
    trend = "Bullish"
elif net_change < 0:
    trend = "Bearish"
else:
    trend = "Neutral"

print(f"Trend outlook: {trend}")

if percent_change > 0 and up_days > down_days:
    print("Signal: Strong upward momentum is visible.")
elif percent_change < 0 and down_days > up_days:
    print("Signal: Downward pressure is visible.")
else:
    print("Signal: Market is relatively stable or mixed.")

print("\n==============================")

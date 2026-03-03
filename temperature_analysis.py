# Name: Magudeeswari A
# Roll Number:  iitp_aimltn_2602349
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Write your code here
# Initialize with the first element
highest = temperatures[0]
lowest = temperatures[0]

# Traverse using a for loop (no max()/min())
for t in temperatures:
    if t > highest:
        highest = t
    if t < lowest:
        lowest = t

print(f"Highest Temperature: {highest}℃")
print(f"Lowest Temperature: {lowest}℃")


print("===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
# Write your code here
hot_days = 0
for t in temperatures:
    if t <= 30:
        continue  # skip non-hot days
    hot_days += 1
print(f"Hot Days (>30℃): {hot_days}")


print("===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]
# Write your code here
hot_days_before_alert = 0
alert_day_index = None

# day counter starts at 1 based on problem statement
for day, t in enumerate(temperatures, start=1):
    if t >= 40:
        alert_day_index = day
        break  # stop immediately on extreme temperature
    if t > 30:
        hot_days_before_alert += 1

print(f"Hot Days before alert: {hot_days_before_alert}")
if alert_day_index is not None:
    print(f"Alert! Extreme temperature {temperatures[alert_day_index-1]}℃ detected on Day {alert_day_index}")

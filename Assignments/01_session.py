"""
Create a script named 'expense_total.py' with the same 5 expenses and the same total,
 run it from the Anaconda Prompt with `python expense_total.py`, and save a screenshot of the output
 as 'run_proof.png'. Then run Restart & Run All in the notebook
and check that both totals match. Hint: Use `cd` to move into your folder before running the script.
"""

food_expense = 250
bus_fare = 80
mobile_recharge = 299
snacks = 60
stationery = 120

print("Food: Rs.", food_expense)
print("Bus fare: Rs.", bus_fare)
print("Mobile recharge: Rs.", mobile_recharge)
print("Snacks: Rs.", snacks)
print("Stationery: Rs.", stationery)

total = food_expense + bus_fare + mobile_recharge + snacks + stationery
print("Total expenses: Rs.", total)
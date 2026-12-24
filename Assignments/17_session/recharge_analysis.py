from recharge_utils import price_per_gb,validity_label
"""
1. Create a module file 'recharge_utils.py' with the functions `price_per_gb(price_inr, data_gb)`
and `validity_label(days)` (returning 'Monthly' for 28 to 31 days, 'Quarterly' for 84 to 90, otherwise 'Other').
In a new notebook 'recharge_analysis.ipynb' import it and print results for 4 fictional recharge plans.
Hint: Keep both files in one folder and restart the kernel after editing the module.
"""



# Four fictional recharge plan

plans = [
    {"name": "Basic Plan", "price": 199, "data": 28, "days": 28},
    {"name": "Smart Plan", "price": 299, "data": 42, "days": 30},
    {"name": "Premium Plan", "price": 799, "data": 168, "days": 84},
    {"name": "Value Plan", "price": 149, "data": 12, "days": 14}
]

for plan in plans:
    cost = price_per_gb(plan["price"],plan["data"])
    validity = validity_label(plan["days"])

    print(f"Plan Name: {plan['name']}")
    print(f"Price Rs : {plan['price']}")
    print(f"Data : {plan['data']}")
    print(f"Price Per GB: Rs {cost:.2f}")
    print(f"Validity:{validity}")
    print("-"*35)


"""
2 In 'recharge_analysis.ipynb' use the `statistics` module on 8 monthly data-usage values in GB you 
type: print `mean()`, `median()` and `stdev()` rounded to 2 decimals. 
Also use `math.ceil()` to print how many 28-day recharges cover 100 days.
"""

import statistics
import math

#Monthly data usages in GB
data_usages = [25,30,28,40,32,45,38]

#Calculate statistical values
mean_usages = statistics.mean(data_usages)
median_usages = statistics.median(data_usages)
std_usages = statistics.stdev(data_usages)

print("=========================================== QUESTION 2 ====================================================")
print("Monthly Data Usage Analysis")
print("Mean:", round(mean_usages, 2), "GB")
print("Median:", round(median_usages, 2), "GB")
print("Standard Deviation:", round(std_usages, 2), "GB")

total_days = 100
recharge_validity = 28

recharges_needed = math.ceil(total_days / recharge_validity)

print("\nRecharge Calculation")
print("Total Days:", total_days)
print("Recharge Validity:", recharge_validity, "days")
print("Recharges Needed:", recharges_needed)


"""
3.se `datetime.strptime` with format '%d/%m/%Y' to read the recharge date '05/11/2025', 
add each of 5 plan validities with `timedelta(days=...)`, and print the expiry dates in DD/MM/YYYY 
using `strftime`. Create the folder 'recharge_out' with `os.makedirs('recharge_out', exist_ok=True)`
 and save the results as 'recharge_out/expiry_dates.txt'
"""


import datetime
import os

# Original recharge date

print("================================================== QUESTION 3=====================================================")
recharge_date = datetime.datetime.strptime(
    "05/11/2025", "%d/%m/%Y"
)

# Five fictional recharge plans and their validity
plans = [
    {"name": "Basic Plan", "validity": 28},
    {"name": "Smart Plan", "validity": 30},
    {"name": "Monthly Plus", "validity": 31},
    {"name": "Quarterly Plan", "validity": 84},
    {"name": "Premium Plan", "validity": 90}
]

# Create output folder
os.makedirs("recharge_out", exist_ok=True)

# Store results
results = []

for plan in plans:
    expiry_date = recharge_date + datetime.timedelta(
        days=plan["validity"]
    )

    formatted_date = expiry_date.strftime("%d/%m/%Y")

    result = (
        f"Plan: {plan['name']} | "
        f"Validity: {plan['validity']} days | "
        f"Expiry Date: {formatted_date}"
    )

    print(result)
    results.append(result)

# Save results to text file
with open("recharge_out/expiry_dates.txt", "w") as file:
    file.write("\n".join(results))

print("\nResults saved successfully!")


"""
4: Create a virtual environment with `python -m venv recharge_env`, activate it, 
run `python -m pip install --upgrade pip` and `pip list > env_packages.txt`, and
 submit the file 'env_packages.txt'. Constraint: Install no other package;
  NumPy and pandas are taught later. Hint: On Windows the activate command is `recharge_env\Scripts\activate`.<
"""

"""
Commands performed:
1. python -m venv recharge_env
2. Used the environment's Python executable (equivalent to activation).
3. python -m pip install --upgrade pip
4. pip list > env_packages.txt

=> The virtual environment is located at /mnt/data/recharge_env.
For your Windows computer, use:
python -m venv recharge_env
recharge_env\Scripts\activate
python -m pip install --upgrade pip
pip list > env_packages.txt
"""
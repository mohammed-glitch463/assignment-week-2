# Static version
total_bill = 347500
tax = 0.10
people = 4

total_after_tax = total_bill + (total_bill * tax)
each_person = total_after_tax / people

print("Total after tax:", total_after_tax)
print("Each person pays:", each_person)


# Dynamic version
total_bill = float(input("Enter total bill: "))
people = int(input("Enter number of people: "))

total_after_tax = total_bill * 1.10
each_person = total_after_tax / people

print("Total after tax:", total_after_tax)
print("Each person pays:", each_person)

# Dynamic version
hours = float(input("Enter hours: "))
minutes = float(input("Enter minutes: "))
rate = float(input("Enter hourly rate: "))

total_hours = hours + (minutes / 60)
total_payment = total_hours * rate

print("Total payment:", total_payment)

laptop_price = float(input("Enter laptop price: "))
monthly_saving = float(input("Enter monthly saving: "))

months = laptop_price / monthly_saving

print("Months needed:", months)
import math
print("Months needed:", math.ceil(months))
# Static
distance = 180
fuel_price = 13000
consumption = 40

liters_needed = distance / consumption
total_cost = liters_needed * fuel_price

print("Fuel cost:", total_cost)


# Dynamic
distance = float(input("Enter travel distance (km): "))

liters_needed = distance / 40
total_cost = liters_needed * 13000

print("Fuel cost:", total_cost)
base_salary = 5000000
allowance = 750000

gross_salary = base_salary + allowance
bpjs = gross_salary * 0.02
tax = gross_salary * 0.05

net_salary = gross_salary - bpjs - tax

print("Net salary:", net_salary)
import math

length = float(input("Enter length: "))
width = float(input("Enter width: "))
height = float(input("Enter height: "))

wall_area = 2 * (length * height) + 2 * (width * height)
paint_needed = math.ceil(wall_area / 10)

print("Total wall area:", wall_area)
print("Paint cans needed:", paint_needed)
import math

people = int(input("Enter number of people: "))

daily_need = people * 2.5
weekly_need = daily_need * 7

gallons = math.ceil(weekly_need / 19)
total_cost = gallons * 19000

print("Weekly water need:", weekly_need)
print("Gallons needed:", gallons)
print("Total budget:", total_cost)
initial_price = 12000000
salvage_value = 2000000
life = 4

annual_depreciation = (initial_price - salvage_value) / life
value_after_2_years = initial_price - (annual_depreciation * 2)

print("Annual depreciation:", annual_depreciation)
print("Value after 2 years:", value_after_2_years)
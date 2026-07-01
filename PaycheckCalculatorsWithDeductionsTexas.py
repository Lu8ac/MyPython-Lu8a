# Name: Luz Ochoa
# Program: Paycheck
#Shows how to format output like a cashier's receipt

# Initialize
employee_name = str
pay_rate = 0.0
hours_worked = 0.0
voluntary_annuity = 0.0
previous_annuity_balance = 0.0
standard_pay =0.0
ssi_tax =0.0
medicare_tax =0.0
total_deductions =0.0
net_pay =0.0
previous_annuity_balance =0.0
new_annuity_balance =0
match = voluntary_annuity

#Constants
SOCIAL_SECURITY_RATE = 0.062  # is 6.2%
MEDICARE_RATE = 0.0145

#Input
print("Shows how to format output like a cashier's receipt")
employee_name = str(input("Enter Employee Name: "))
pay_rate = float(input("Enter Hourly Pay Rate: "))
hours_worked = float(input("Enter Hours Worked: "))
voluntary_annuity = float(input("Enter Amt to be Saved in Annuity: "))
previous_annuity_balance = float(input("Enter Current Annuity Balance: "))



#Process
standard_pay = pay_rate * hours_worked

ssi_tax = standard_pay * SOCIAL_SECURITY_RATE
medicare_tax = standard_pay * MEDICARE_RATE
total_deductions = ssi_tax + medicare_tax + voluntary_annuity

net_pay = standard_pay - total_deductions +match

#Annuity
new_annuity_balance = previous_annuity_balance + voluntary_annuity
 
#Output encuentr el centro con el titulo y la de mas larga de la
#izquierda en este caso 17 ese es el centro
print()
print(f"{"Employee:":>1} {employee_name:<10}")
print()
print("PROGRAMS R US: WEEKLY PAYCHECK")
print("——————————————————————————————")
print()
print("Gross Paycheck Calculations")
print(f"{' Hourly Pay Rate':17} {pay_rate:12.2f}")
print(f"{' Hours Worked':17} {hours_worked:12.2f}")
print(f"{' Total Gross Pay':17} {standard_pay:12.2f}")
print()
print("Deduction Calculations")
print(f"{' SSI Tax':17} {ssi_tax:12.2f}")
print(f"{' Medicare Tax':17} {medicare_tax:12.2f}")
print(f"{' Annuity Savings':17} {voluntary_annuity:12.2f}")
print(f"{' Total Deductions':17} {total_deductions:12.2f}")
print()
print(f"{' Total Net Pay':17} {net_pay:12.2f}")
print()
print("Annuity Calculations")
print(f"{' Previous Balance':17} {previous_annuity_balance:12.2f}")
print(f"{' Emp. Contrib':17} {voluntary_annuity:12.2f}")
print(f"{' Company Match':17} {match:12.2f}")
print(f"{' New Balance':17} {new_annuity_balance:12.2f}")


#Teste
print()
print("Data Test--------------------------------")
print(f"employee_name = {employee_name}")
print(f"pay_rate = {pay_rate}")
print(f"hours_worked = {hours_worked}")
print(f"voluntary_annuity = {voluntary_annuity}")
print(f"previous_annuity_balance = {previous_annuity_balance}")
print(f"standard_pay = {standard_pay}")
print(f"ssi_tax = {ssi_tax}")
print(f"medicare_tax = {medicare_tax}")
print(f"total_deductions = {total_deductions}")
print(f"net_pay = {net_pay}")
print(f"previous_annuity_balance = {previous_annuity_balance}")
print(f"new_annuity_balance = {new_annuity_balance}")
 
 



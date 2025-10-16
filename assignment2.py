family_name = input("Enter family name: ")
income = int(input("Combined monthly income: "))

print("\nEnter fixed expenses:")
mortgage = int(input(" Mortgage/Rent: "))
insurance = int(input(" Insurance: "))
car_payment = int(input(" Car payment: "))
utilities = int(input(" Utilities: "))

print("\nEnter variable expenses:")
groceries = int(input(" Groceries: "))
childcare = int(input(" Childcare: "))
activities = int(input(" Family activities: "))

current_fund = int(input("\nCurrent vacation fund balance: "))
vacation_cost = int(input("Vacation cost target: "))
months = int(input("Months until vacation date: "))

t_fixed = mortgage + insurance + car_payment + utilities
t_variable = groceries + childcare + activities
t_expens = t_fixed + t_variable

monthly_s = income - t_expens
s_r_percentage = (monthly_s / income) * 100 if income > 0 else 0
projected_f = current_fund + (monthly_s * months)
t_needed = vacation_cost - current_fund
m_needed = t_needed / months if months > 0 else 0
m_shortfall = monthly_s - m_needed
t_shortfall = projected_f - vacation_cost

emergency_status = s_r_percentage < 10
needs_improvement = s_r_percentage >=10 and s_r_percentage < 10
stable = s_r_percentage >= 15 and s_r_percentage < 25
strong = s_r_percentage >= 25
v_affordable = projected_f >= vacation_cost 

print("\n Family Budget Report ")
print((f"Family Name: {family_name}"))
print("\n Income and Expenses ")
print(f"Total Fixed Expenses: {t_fixed}")
print(f"Total variable Expenses: {t_variable}")
print(f"Total Monthly Expenses: {t_expens}")

print("\n Savings Metrics ")
print(f"Monthly Savings Potential: {monthly_s}")
print(f"Savings Rate: {s_r_percentage}")
print(f"Current Vacation Fund: {current_fund}")
print(f"Projected Fund at Vacation Date: {projected_f}")

print("\n Vacation Goal Analysis ")
print(f"Target Vacation Cost: {vacation_cost}")
print(f"Total Amount Needed: {t_needed}")
print(f"Monthly Savings Needed: {m_needed}")
print(f"Monthly Shortfall/Surplus: {m_shortfall}")
print(f"Total Shortfall/Surplus at Vacation Date: {t_shortfall}")

print("\n Financial Health Indicators (True/false) ")
print(f"Emergency Status (<10%): {emergency_status}")
print(f"Needs Improvement (10-15%): {needs_improvement}")
print(f"Stable (15-25%): {stable}")
print(f"Strong (>=25%): {strong}")
print(f"vacation Affordable: {v_affordable}")
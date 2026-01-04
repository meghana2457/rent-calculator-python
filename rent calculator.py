#rent calculator in python
#inputs we have to give
# 1.total rent
# 2.total foood ordered
# 3.Electtricity units spend
# 4.charge per units
# 5.persons living in hostel/flat
##outputs
#Total amount you've to pay is

rent=int(input("enter your flat/hostel rent"))
food=int(input("enter the amount of food you have ordered"))
electricity_units=int(input("enter the total of electricity spend"))
charge_per_unit=int(input("enter the charge per unit"))
persons=int(input("enter the no.of persond living in flat/hostel"))

#now we have to add all the inputs but, here we cant add electricity bill and charge per unit
#if we add them the result would be wrong so, we need to multiply them

total_electric_bill = electricity_units*charge_per_unit
final_bill=(rent+food+total_electric_bill)//persons


#now print the output that every persons share

print("Each persons bill have to be payed=",final_bill)




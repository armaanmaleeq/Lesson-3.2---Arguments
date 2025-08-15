# Total Tip Calc

def total_calc(bill_amount, tip_perc):
    total = bill_amount * (1 + 0.01 * tip_perc)
    total = round(total, 2)
    print(f"\nPlease pay {total}\n")
    
bill_amount_inp = int(input("\nEnter your bill amount: "))
tip_perc_inp = int(input("Enter tip percentage: "))

total_calc(bill_amount_inp, tip_perc_inp)
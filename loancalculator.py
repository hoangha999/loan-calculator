# write your code here
import math
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--payment', type=float)
parser.add_argument('--principal', type=float)
parser.add_argument('--interest', type=float)
parser.add_argument('--periods', type=float)
parser.add_argument('--type', type = str)



args = parser.parse_args()

if args.type is None:
    print("Incorrect parameters")
    exit()

if args.type not in ['annuity', 'diff']:
    print("Incorrect parameters")
    exit()
for arg in [args.payment, args.principal, args.interest, args.periods]:
    if arg is not None and arg <= 0:
        print("Incorrect parameters")
        exit()

if args.interest is None or args.interest <= 0:
    print("Incorrect parameters")
    exit()

i = args.interest/100/12

if args.type == 'diff':
    total_paid = 0
    for m in range(1, int(args.periods) + 1):
        dm = math.ceil(args.principal / args.periods +
                       i * (args.principal - (args.principal * (m - 1) / args.periods)))
        total_paid += dm
        print(f"Month {m}: payment is {dm}")
    print(f"\nOverpayment = {int(total_paid - args.principal)}")

if args.type == 'annuity':
    if args.payment is None:
        A = math.ceil(args.principal * (i * (1 + i) ** args.periods) / ((1 + i) ** args.periods - 1))
        print(f"Your monthly payment = {A}!")

    elif args.principal is None:
        P = args.payment / ((i * (1 + i) ** args.periods) / ((1 + i) ** args.periods - 1))
        print(f"Your loan principal = {round(P)}!")

    elif args.periods is None:
        n = math.ceil(math.log(args.payment / (args.payment - i * args.principal), 1 + i))
        years, months = divmod(n, 12)
        if years > 0 and months > 0:
            print(f"It will take {years} years and {months} months to repay this loan!")
        elif years > 0:
            print(f"It will take {years} years to repay this loan!")
        else:
            print(f"It will take {months} months to repay this loan!")
        overpayment = int(args.payment * n - args.principal)
        print(f"Overpayment = {overpayment}")






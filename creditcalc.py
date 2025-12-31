# write your code here
import argparse

import math

parser = argparse.ArgumentParser(description='Calculate monthly payments for a loan.')

parser.add_argument('--type')
parser.add_argument('--payment')
parser.add_argument('--principal')
parser.add_argument('--periods')
parser.add_argument('--interest')

args = parser.parse_args()

payment_type = args.type if args.type else None
payment = float(args.payment) if args.payment else None
principal = float(args.principal) if args.principal else None
periods = float(args.periods) if args.periods else None
interest = float(args.interest) if args.interest else None

i = None

arg_count = sum([1 for arg in [payment_type, payment, principal, periods, interest] if arg is not None])

if arg_count < 4:
    print('Incorrect parameters')
    exit()

for arg in [payment, principal, periods, interest]:
    if arg is not None and arg < 0:
        print('Incorrect parameters')
        exit()

if payment_type not in ('annuity', 'diff'):
    print('Incorrect parameters')
    exit()

if payment_type == 'diff' and payment is not None:
    print('Incorrect parameters')
    exit()

if interest is None:
    print('Incorrect parameters')
    exit()

if interest:
    i = interest / 1200


if payment_type == 'diff':
    sum_of_payments = 0
    for month in range(1, int(periods) + 1):
        payment = ((principal / periods)
                   + (i * (principal - (principal * (month - 1) / periods))))
        payment = math.ceil(payment)
        sum_of_payments += payment
        print(f'Month {month}: payment is {payment}')

        if month == int(periods):
            print(f'Overpayment = {int(sum_of_payments - principal)}')
    exit()

if payment_type == 'annuity':
    if payment and principal and interest:

        periods = math.log((
                payment
                / (payment - (i * principal))
        ), 1 + i)

        periods = math.ceil(periods)

        years = math.floor(periods / 12)
        months = periods % 12

        print(f"It will take {
            f'{years} year{'s' if years > 1 else ''}' if years > 0 else ''
        } and {
            f'{months} month{'s' if months > 1 else ''}' if months > 0 else ''
        } to repay this loan!")
        print(f'Overpayment = {int((payment * periods) - principal)}')

    elif principal and periods and interest:

        payment = math.ceil(
            principal * (
                    (i * ((1 + i) ** periods))
                    / (((1 + i) ** periods) - 1)
            )
        )

        print(f"Your annuity payment = {payment}!")
        print(f'Overpayment = {int((payment * periods) - principal)}')

    elif payment and periods and interest:

        principal = math.floor(
            payment / (
                (i * ((1 + i) ** periods)) /
                (((1 + i) ** periods) - 1)
            )
        )

        print(f"Your loan principal = {principal}!")
        print(f'Overpayment = {int((payment * periods) - principal)}')
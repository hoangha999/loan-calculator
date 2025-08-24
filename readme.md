# Loan Calculator

A simple Python program to calculate **loan payments** for both **annuity** and **differentiated** payment types.

This calculator can compute:

- Monthly payment for annuity loans
- Loan principal for annuity loans
- Number of payments (months) to repay the loan
- Differentiated payments (where monthly payments decrease over time)
- Overpayment (total interest paid)

---

## Features

1. **Annuity Payments**  
   - Fixed monthly payment
   - Calculate missing parameter if others are provided

2. **Differentiated Payments**  
   - Monthly payments decrease gradually
   - Calculate payments for each month
   - Overpayment calculation included

3. **Error Handling**  
   - Invalid parameters (negative numbers, missing interest, or invalid type) are detected
   - Displays `Incorrect parameters` when input is invalid

---

## Installation

Make sure you have Python installed (Python 3.6+ recommended).

```bash
git clone https://github.com/hoangha999/loan-calculator.git
cd loan-calculator

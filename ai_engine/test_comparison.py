from bill_comparison import compare_bills

result = compare_bills(
    previous_units=150,
    current_units=300,
    previous_amount=900,
    current_amount=1650
)

print("BILLWISE AI ANALYSIS")
print("--------------------")

for key, value in result.items():
    print(key, ":", value)
import pandas as pd

# Load your pension data CSV
df = pd.read_csv("C:\\Users\\Lenovo T470\\Desktop\\SCHOOL WORK\\INTRO TO PYTHON\\PYTHON ASSIGNMENT\\PENSION DATA-CSV.csv")

# Converting all string values in the "Total Column" to numeric
df["Total"] = pd.to_numeric(df["Total"].astype(str).str.replace(",", ""), errors="coerce")

# Ask user to enter SSN
ssn = input("Enter your SSN: ")

# Filter data for that SSN
member_data = df[df["SSN"] == ssn]

# Check if SSN exists
if member_data.empty:
    print("SSN not found, Member not registered.")
else:
    # Count periods
    total_periods = member_data["Period"].count()


    # Sum gross amount
    total_gross = member_data["Total"].sum()

    print(f"Total Periods Found: {total_periods}")

    # Qualification check
    if total_periods >= 60:
        print("You qualify for the benefit.")
        print(f"Total Gross Amount: {total_gross}")
    else:
        print("You do not qualify for the 20% partil benefit.")
        months_remaining = 60 - total_periods
        print(f"Months remaining to qualify: {months_remaining}")


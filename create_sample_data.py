"""
Create a sample Excel file for testing the Excel tool
"""
import pandas as pd

# Create sample employee data
data = {
    'Employee Name': [
        'Alice Johnson',
        'Bob Smith', 
        'Carol Williams',
        'David Brown',
        'Eva Martinez'
    ],
    'Department': [
        'Engineering',
        'Engineering',
        'Marketing',
        'Sales',
        'Engineering'
    ],
    'Task Count': [
        45,
        67,
        32,
        28,
        53
    ],
    'Completion Rate': [
        0.92,
        0.88,
        0.95,
        0.91,
        0.89
    ]
}

# Create DataFrame
df = pd.DataFrame(data)

# Save to Excel file
df.to_excel('data.xlsx', index=False)

print("✓ Created data.xlsx successfully!")
print(f"\nData preview:")
print(df.to_string(index=False))
print(f"\nHighest Task Count: {df['Task Count'].max()} ({df.loc[df['Task Count'].idxmax(), 'Employee Name']})")

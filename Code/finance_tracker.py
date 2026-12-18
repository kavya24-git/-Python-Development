import csv
import json
import os
import sys

def load_category_rules(rules_file="rules.json"):
    if os.path.exists(rules_file):
        with open(rules_file, "r") as f:
            return json.load(f)
    return {}

def categorize_description(description, rules):
    for keyword, category in rules.items():
        if keyword.lower() in description.lower():
            return category
    return "Other"

def process_finance_csv(csv_filepath, rules_file="rules.json"):
    if not os.path.exists(csv_filepath):
        print(f"Error: File '{csv_filepath}' not found.")
        return

    rules = load_category_rules(rules_file)

    total_income = 0.0
    total_expense = 0.0
    category_expenses = {}
    expenses_list = []
    skipped_rows = 0

    with open(csv_filepath, mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        
        required_columns = {'date', 'description', 'amount', 'type'}
        if not reader.fieldnames or not required_columns.issubset(set(reader.fieldnames)):
            print(f"Error: CSV missing required columns: {required_columns}")
            return

        for row in reader:
            try:
                amount = float(row['amount'])
                trans_type = row['type'].strip().lower()
                desc = row['description'].strip()

                if trans_type == 'income':
                    total_income += amount
                elif trans_type == 'expense':
                    total_expense += amount
                    category = categorize_description(desc, rules)
                    category_expenses[category] = category_expenses.get(category, 0.0) + amount
                    expenses_list.append((desc, amount))
                else:
                    skipped_rows += 1
            except (ValueError, KeyError):
                skipped_rows += 1

    savings = total_income - total_expense
    sorted_expenses = sorted(expenses_list, key=lambda x: x[1], reverse=True)[:5]

    # Generate Report Text
    report_lines = []
    report_lines.append("==========================================")
    report_lines.append("       PERSONAL FINANCE REPORT            ")
    report_lines.append("==========================================")
    report_lines.append(f"Total Income  : Rs {total_income:.2f}")
    report_lines.append(f"Total Expense : Rs {total_expense:.2f}")
    report_lines.append(f"Net Savings   : Rs {savings:.2f}")
    report_lines.append(f"Skipped Rows  : {skipped_rows}")
    report_lines.append("\n--- Spending by Category ---")

    for cat, amt in category_expenses.items():
        percentage = (amt / total_expense * 100) if total_expense > 0 else 0
        report_lines.append(f"{cat:<15}: Rs {amt:>8.2f} ({percentage:>5.1f}%)")

    report_lines.append("\n--- Top 5 Biggest Expenses ---")
    for desc, amt in sorted_expenses:
        report_lines.append(f"- {desc:<25}: Rs {amt:.2f}")

    report_lines.append("==========================================")

    full_report = "\n".join(report_lines)
    print(full_report)

    # Save to report.txt
    with open("report.txt", "w", encoding='utf-8') as report_file:
        report_file.write(full_report)

    print("\n[INFO] Summary saved to 'report.txt'")

if __name__ == "__main__":
    csv_file = sys.argv[1] if len(sys.argv) > 1 else "statement.csv"
    process_finance_csv(csv_file)
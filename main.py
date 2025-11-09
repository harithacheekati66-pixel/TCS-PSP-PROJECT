import csv
from models.account import Account
from models.income import Income
from models.expense import Expense
from reports.report_generator import ReportGenerator, Visualizer
import os


DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'sample_transactions.csv')

def load_sample(account: Account, path=DATA_FILE):
    with open(path, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            typ = row['type']
            date = row['date']
            amount = float(row['amount'])
            category = row['category']
            note = row.get('note', '')
            if typ.lower() == 'income':
                t = Income(amount, category, date, note)
            else:
                t = Expense(amount, category, date, note)
            account.add_transaction(t)

def interactive_cli():
    acc = Account(owner='Student', initial_balance=0.0)
    print('Loading sample transactions...')
    load_sample(acc)
    rg = ReportGenerator(acc)

    while True:
        print('\\nPersonal Finance Tracker')
        print('1) Show balance')
        print('2) Add income')
        print('3) Add expense')
        print('4) Monthly report')
        print('5) List transactions')
        print('0) Exit')
        choice = input('Choose: ').strip()
        if choice == '1':
            print(f'Balance: {acc.get_balance():.2f}')
        elif choice == '2':
            amt = input('Amount: ')
            cat = input('Category: ')
            date = input('Date (YYYY-MM-DD): ')
            note = input('Note (optional): ')
            t = Income(float(amt), cat, date, note)
            acc.add_transaction(t)
            print('Income added.')
        elif choice == '3':
            amt = input('Amount: ')
            cat = input('Category: ')
            date = input('Date (YYYY-MM-DD): ')
            note = input('Note (optional): ')
            t = Expense(float(amt), cat, date, note)
            acc.add_transaction(t)
            print('Expense added.')
        elif choice == '4':
            y = int(input('Year (e.g. 2025): '))
            m = int(input('Month (1-12): '))
            report = rg.monthly_report(y, m)
            print('\\n' + rg.pretty_print(report))
            vis = Visualizer(report)
            vis.show_bar_chart()
            vis.show_pie_chart()
        elif choice == '5':
            for t in acc.get_transactions():
                print(t.to_dict())
        elif choice == '0':
            break
        else:
            print('Invalid choice')

if __name__ == '__main__':
    interactive_cli()

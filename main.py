from purchase_analyzer import read_purchases, count_errors, write_report

input_file = "purchases.txt"
output_file = "report.txt"

def main():
    purchases = read_purchases(input_file)
    errors = count_errors(input_file)
    write_report(purchases, errors, output_file)

if __name__ == "__main__":
    main()
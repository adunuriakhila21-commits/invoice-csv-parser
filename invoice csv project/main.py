import csv
from datetime import datetime

with open("practice-data.csv", "r")as file:
     data = csv.DictReader(file)
     with open("error_log.txt", "w") as log_file:
         with  open("output.csv", "w", newline="")as output_file:
             writer = csv.writer(output_file)
             writer.writerow(["invoice_id", "date", "customer_code",
                 "quantity", "unit_price", "tax_rate"])
             for row in data:
                  try:
                       date = datetime.strptime(row["date"], "%Y-%m-%d").date()
                       quantity = int(row["quantity"])
                       unit_price = int(row["unit_price"])
                       tax_rate = int(row["tax_rate"])
                       print(date)
                       print(quantity, unit_price, tax_rate)
                       writer.writerow([
                            row["invoice_id"],
                            date,
                            row["customer_code"],
                            quantity,
                            unit_price,
                            tax_rate
                        ])
                  except ValueError:
                       log_file.write("Invalid data found in row: {}\n".format(row))


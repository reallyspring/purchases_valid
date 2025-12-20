def read_purchases(path):
    purchases = []
    errors = 0

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if line == "":
                errors += 1
                continue

            parts = line.split(";")

            if len(parts) != 5:
                errors += 1
                continue

            date, category, name, price, qty = parts

            category = category.strip()
            name = name.strip()

            try:
                price = float(price)
                qty = float(qty)
            except ValueError:
                errors += 1
                continue

            if price < 0 or qty < 0:
                errors += 1
                continue

            purchase = {
                "date": date,
                "category": category,
                "name": name,
                "price": price,
                "qty": qty
            }

            purchases.append(purchase)

    return purchases


def count_errors(path):
    errors = 0

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if line == "":
                errors += 1
                continue

            parts = line.split(";")
            if len(parts) != 5:
                errors += 1
                continue

            try:
                price = float(parts[3])
                qty = float(parts[4])
            except ValueError:
                errors += 1
                continue

            if price < 0 or qty < 0:
                errors += 1

    return errors


def total_spent(purchases):
    total = 0.0
    for p in purchases:
        total += p["price"] * p["qty"]
    return total


def spent_by_category(purchases):
    result = {}

    for p in purchases:
        category = p["category"]
        cost = p["price"] * p["qty"]

        if category not in result:
            result[category] = 0.0

        result[category] += cost

    return result


def top_n_expensive(purchases, n=3):
    sorted_purchases = sorted(purchases, key=lambda p: p["price"] * p["qty"], reverse=True)
    return sorted_purchases[:n]


def write_report(purchases, errors, out_path):
    total = total_spent(purchases)
    by_category = spent_by_category(purchases)
    top3 = top_n_expensive(purchases, 3)

    with open(out_path, "w", encoding="utf-8") as file:
        file.write(f"Валидных покупок: {len(purchases)}\n")
        file.write(f"Ошибочных строк: {errors}\n\n")

        file.write(f"Общая сумма трат: {total:.2f}\n\n")

        file.write("Траты по категориям:\n")
        for category, value in by_category.items():
            file.write(f"- {category}: {value:.2f}\n")

        file.write("\nТоп-3 самых дорогих покупок:\n")
        for p in top3:
            cost = p["price"] * p["qty"]
            file.write(f"- {p['name']} ({p['category']}): {cost:.2f}\n")
from core.logic import factorial, fibonacci, power
from core.db import init_db, log_request, get_all_requests


def main():
    init_db()

    while True:
        print("\n--- Meniu Math CLI ---")
        print("1. Calculeaza factorial")
        print("2. Calculeaza Fibonacci")
        print("3. Calculeaza putere (base ^ exponent)")
        print("4. Afiseaza istoric")
        print("5. Iesire")

        opt = input("Alege o optiune (1-5): ").strip()

        if opt == "1":
            try:
                n = int(input("n = "))
                result = factorial(n)
                log_request("fact", str(n), str(result))
                print(f"Factorial({n}) = {result}")
            except ValueError as e:
                print(f"Eroare: {e}")
        elif opt == "2":
            try:
                n = int(input("n = "))
                result = fibonacci(n)
                log_request("fib", str(n), str(result))
                print(f"Fibonacci({n}) = {result}")
            except ValueError as e:
                print(f"Eroare: {e}")
        elif opt == "3":
            try:
                base = float(input("base = "))
                exp = int(input("exponent = "))
                result = power(base, exp)
                log_request("pow", f"{base},{exp}", str(result))
                print(f"{base}^{exp} = {result}")
            except ValueError as e:
                print(f"Eroare: {e}")
        elif opt == "4":
            rows = get_all_requests()
            if not rows:
                print("Nu exista inregistrari.")
            else:
                for row in rows:
                    id_, op, input_data, result, timestamp = row
                    print(f"[{timestamp}] {op.upper()}({input_data}) = {result}")
        elif opt == "5":
            print("Iesire...")
            break
        else:
            print("Optiune invalida.")


if __name__ == "__main__":
    main()

import subprocess
import sys
import os


def run_cli():
    subprocess.run([sys.executable, "cli.py"])


def run_menu():
    subprocess.run([sys.executable, "run.py"])


def run_gui():
    subprocess.run([sys.executable, "gui.py"])


def run_api():
    subprocess.run([sys.executable, "-m", "uvicorn", "api:app", "--reload"])


def main():
    while True:
        print("\n=== MathProject – Modul Principal ===")
        print("1. Rulare CLI (click)")
        print("2. Rulare meniu cu input()")
        print("3. Rulare interfata grafica (GUI)")
        print("4. Rulare server API (FastAPI)")
        print("5. Iesire")

        opt = input("Alege o opțiune: ").strip()

        if opt == "1":
            run_cli()
        elif opt == "2":
            run_menu()
        elif opt == "3":
            run_gui()
        elif opt == "4":
            run_api()
        elif opt == "5":
            break
        else:
            print("Optiune invalida.")


if __name__ == "__main__":
    main()

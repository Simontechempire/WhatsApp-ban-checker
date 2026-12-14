import os
import sys
from ban_checker import check_ban
from unban_checker import check_unban
from status_checker import check_status
from telegram import send_to_telegram

def banner():
    print("""
    ╔══════════════════════════════╗
    ║  💀 WHATSAPP BAN CHECKER     ║
    ║  Version 1.0                 ║
    ╠══════════════════════════════╣
    ║  [1] Check Ban               ║
    ║  [2] Check Unban Time        ║
    ║  [3] Check Status            ║
    ║  [4] Send Results to Telegram║
    ║  [5] Exit                    ║
    ╚══════════════════════════════╝
    """)

def main():
    while True:
        banner()
        choice = input("    Enter choice: ")

        if choice == "1":
            number = input("    Enter number: ")
            result = check_ban(number)
            print(result)

        elif choice == "2":
            number = input("    Enter number: ")
            result = check_unban(number)
            print(result)

        elif choice == "3":
            number = input("    Enter number: ")
            result = check_status(number)
            print(result)

        elif choice == "4":
            number = input("    Enter number: ")
            result = check_ban(number)
            send_to_telegram(result)

        elif choice == "5":
            print("    Goodbye!")
            sys.exit()

        else:
            print("    Invalid choice!")

if __name__ == "__main__":
    main()
  

import os
import time
import random
import sys

# Color Codes
G = "\033[0;32m" # Green
R = "\033[0;31m" # Red
C = "\033[0;36m" # Cyan
Y = "\033[1;33m" # Yellow
W = "\033[0m"    # Reset

def loading():
    print(f"{Y}System Loading...{W}")
    bar = ["[■□□□□□□□□□]","[■■□□□□□□□□]","[■■■□□□□□□□]","[■■■■□□□□□□]","[■■■■■□□□□□]","[■■■■■■□□□□]","[■■■■■■■□□□]","[■■■■■■■■□□]","[■■■■■■■■■□]","[■■■■■■■■■■]"]
    for i in range(len(bar)):
        time.sleep(0.1)
        sys.stdout.write("\r" + bar[i])
        sys.stdout.flush()
    print(f"\n{G}Ready to Go!{W}\n")

def main_menu():
    while True:
        os.system('clear')
        print(f"""{C}
  ██████╗ ██╗██████╗  ██████╗ ██╗   ██╗
  ██╔══██╗██║██╔══██╗██╔═══██╗╚██╗ ██╔╝
  ██████╔╝██║██║  ██║██║   ██║ ╚████╔╝ 
  ██╔══██╗██║██║  ██║██║   ██║  ╚██╔╝  
  ██║  ██║██║██████╔╝╚██████╔╝   ██║   
  ╚═╝  ╚═╝╚═╝╚═════╝  ╚═════╝    ╚═╝   
        {Y}Md Ridoy's Advanced Control Panel{W}
        """)
        print(f"{G}[1]{W} Hacker Matrix Animation")
        print(f"{G}[2]{W} Play Secret Number Game")
        print(f"{G}[3]{W} Show System Info (Neofetch)")
        print(f"{R}[4] Exit{W}")
        
        choice = input(f"\n{C}Action > {W}")
        
        if choice == '1':
            os.system('pkg install cmatrix -y && timeout 5s cmatrix')
        elif choice == '2':
            num = random.randint(1, 50)
            print(f"{Y}গেস করো ১-৫০ এর মধ্যে সংখ্যাটি কত?{W}")
            while True:
                try:
                    g = int(input("তোমার উত্তর: "))
                    if g < num: print(f"{R}বড় সংখ্যা বলো!{W}")
                    elif g > num: print(f"{R}ছোট সংখ্যা বলো!{W}")
                    else:
                        print(f"{G}জিতে গেছো!{W}"); time.sleep(2); break
                except: break
        elif choice == '3':
            os.system('pkg install neofetch -y && neofetch')
            input("\nBack to menu (Enter)...")
        elif choice == '4':
            print("Shutting down..."); break

if __name__ == "__main__":
    loading()
    main_menu()

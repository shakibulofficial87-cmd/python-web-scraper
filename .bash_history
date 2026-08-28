pkg update && pkg upgrade
pkg install git
pkg install nano
pkg install curl wget
nano main.py
python main.py
pkg install python
python main.py
nano script.py
python script.py
nano script.py
python script.py
rm script.py
nano script.py
python script.py
nano calc.py
nano odd_even.py
python odd_even.py
nano odd_even.py
rm odd_even.py
nano odd_even.py
cat << 'EOF' > odd_even.py
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")
EOF

cat << 'EOF' > odd_even.py
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")
EOF

exit

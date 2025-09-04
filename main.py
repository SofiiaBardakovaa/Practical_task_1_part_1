print("Вас вітає програма, яка перетворює числа з двійкової системи числення в вісімкому, шістнадцяткому та назад!")
binary_number = (input("Ваше двійкове число: "))

def is_binary(number):
    for digit in number:
        if digit != "0" and digit != "1":
            print("Ви ввели невірне двійкове число")
            return False
    return True

def is_octal(number):
    valid_digits = "01234567"
    for digit in number:
        if digit not in valid_digits:
            print("Ви ввели невірне вісімкове число")
            return False
    return True

def is_hex(number):
    valid_digits = "0123456789ABCDEF"
    for digit in number:
        if digit not in valid_digits:
            print("Ви ввели невірне шістнадцяткове число")
            return False
    return True

def bin_to_oct(binary):

    while len(binary) % 3 != 0:
        binary = "0" + binary

    octal = ""

    for i in range(0, len(binary), 3):
        triad = binary[i:i+3]
        octal += str(int(triad, 2))

    return octal

def bin_to_hex(binary):

    while len(binary) % 4 != 0:
        binary = "0" + binary

    hex_str = ""

    for i in range(0, len(binary), 4):
        tetrad = binary[i:i+4]
        hex_str += hex(int(tetrad, 2)).replace('0x','').upper()

    return hex_str

def oct_to_bin(octal):
    return bin(int(octal, 8)).replace('0b','')

def hex_to_bin(hex_str):
    return bin(int(hex_str, 16)).replace('0b','')

if is_binary(binary_number):
    numeral_system = int(input("Напишіть в яку систему числення ви бажаєте перевести двійкове число (8 або 16): "))

    if numeral_system == 8:
        print(bin_to_oct(binary_number))
    else:
        print(bin_to_hex(binary_number))

    vise_versa = input("Чи бажаєте ви спробувати перетворити числа з вісімкової або шістнадцяткової систем числення на двійкову? ").lower()

    if vise_versa == "так":
        number_system = int(input("Яку систему числення ви обираєте? (8 або 16) "))
        entered_number = (input("Ваше число: "))

        if number_system == 8 and is_octal(entered_number):
            print(oct_to_bin(entered_number))
        elif number_system == 16 and is_hex(entered_number):
            print(hex_to_bin(entered_number))
        else:
            print("Ви обрали неправильну систему числення!")
    else:
        print("Дякуємо за використання програми!")


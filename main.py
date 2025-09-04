print("Вас вітає програма, яка перетворює числа з двійкової системи числення в вісімкому, шістнадцяткому та назад!")
binary_number = (input("Ваше двійкове число: "))

def is_binary(number):
    for digit in number:
        if digit != "0" and digit != "1":
            print("Ви ввели невірне двійкове число")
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

if is_binary(binary_number):
    numeral_system = int(input("Напишіть в яку систему числення ви бажаєте перевести двійкове число (8 або 16): "))

    if numeral_system == 8:
        print(bin_to_oct(binary_number))
    else:
        print(bin_to_hex(binary_number))

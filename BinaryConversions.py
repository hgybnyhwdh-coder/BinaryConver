def inputDecimalNumber():
    return int(input("Enter a positive decimal number: "))
def inputbitwidth():
    return int(input("Enter bit width: "))

def convertToBinary(num,bit): 
    binar = ['0'] * bit
    import math
    power = int(math.log(num,2))
    if power >= bit:
        print("number cannot be expressed within the bit width")
        exit()
    summ = 0
    while power >=0:
        number = 2 ** power
        if summ + number <= num:
            summ += number
            binar[bit - 1 - power] = '1'
        power = power - 1
    return (binar)

def switchzeros(num,bit):
    bina = convertToBinary(num,bit)
    invert = bina
    for i in range(len(bina)):
        if invert[i] == '0':
            invert[i] = '1'
        elif invert[i] == '1':
            invert[i] = '0'
    return invert

def complete2(num,bit):
    switchedbinar = switchzeros(num,bit)
    check = True
    i = bit - 1
    while check and i != -1:
        if switchedbinar[i] == '1':
            switchedbinar[i] = '0'
            i = i - 1
        else:
            switchedbinar[i] = '1'
            break
    return ''.join(switchedbinar)

def main():
    print(complete2(inputDecimalNumber(),inputbitwidth()))

if __name__ == "__main__":
    main()




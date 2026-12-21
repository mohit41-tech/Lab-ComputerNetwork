def xor_operation(a, b):
    result = ""
    for i in range(1, len(b)):
        if a[i] == b[i]:
            result += "0"
        else:
            result += "1"
    return result

def mod2_division(data, generator):
    generator_length = len(generator)
    temp = data[:generator_length]
    
    while generator_length < len(data):
        if temp[0] == '1':
            temp = xor_operation(generator, temp) + data[generator_length]
        else:
            temp = xor_operation('0' * generator_length, temp) + data[generator_length]
        generator_length += 1
        
    if temp[0] == '1':
        temp = xor_operation(generator, temp)
    else:
        temp = xor_operation('0' * generator_length, temp)
        
    return temp

# Main Program
data = input("Enter Data: ")
generator = input("Enter generator: ")

# Corrected from notebook: len(append_data, generator) -> (len(generator) - 1)
append_data = data + '0' * (len(generator) - 1)

# Added missing call from notebook to calculate remainder
remainder = mod2_division(append_data, generator)

print("Data : ", data)
print("Generator: ", generator)
print("Append Data : ", append_data)
print("CRC Remainder : ", remainder)

codeword = data + remainder
print("Transmitted Data/Code : ", codeword)
def calculate_parity_bits(data):
    m = len(data)
    r = 0
    while (2 ** r) < (m + r + 1):
        r += 1
    return r

def generate_hamming_code(data):
    m = len(data)
    r = calculate_parity_bits(data)
    total_bits = m + r
    hamming = ['0'] * (total_bits + 1)
    j = 0
    
    for i in range(1, total_bits + 1):
        if (i & (i - 1)) != 0:
            hamming[i] = data[j]
            j += 1
            
    for p in range(r):
        position = 2 ** p
        parity = 0
        for i in range(1, total_bits + 1):
            if i & position:
                parity ^= int(hamming[i])
        hamming[position] = str(parity)
        
    return "".join(hamming[1:])

def detect_and_correct(received):
    n = len(received)
    received = ['0'] + list(received)
    error_position = 0
    parity_position = 1
    
    while parity_position <= n:
        parity = 0
        for i in range(1, n + 1):
            if i & parity_position:
                parity ^= int(received[i])
        if parity != 0:
            error_position += parity_position
        parity_position *= 2
        
    print("\n Error Position:", error_position)
    
    if error_position == 0:
        print("No error Detected.")
        print("Received Codeword:", "".join(received[1:]))
    elif error_position <= n:
        print("Error detection at position:", error_position)
        if received[error_position] == '0':
            received[error_position] = '1'
        else:
            received[error_position] = '0'
        print("Corrected codeword:", "".join(received[1:]))
    else:
        print("Invalid error position:")

# Main Program
data = input("Enter Data bits:")
codeword = generate_hamming_code(data)
print("\n Generated Hamming code:", codeword)
received = input("Enter received Hamming code:")
detect_and_correct(received)
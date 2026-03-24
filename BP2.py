def reverse_bits(n):
    # Convert to binary (remove '0b')
    binary = bin(n)[2:]
    
    # Reverse the binary string
    reversed_binary = binary[::-1]
    
    # Convert back to decimal
    result = int(reversed_binary, 2)
    
    return binary, reversed_binary, result


# Example usage
num = int(input("Enter your original number: "))

original, reversed_bin, result = reverse_bits(num)

print(f"Original Binary: {original}")
print(f"Reversed Binary: {reversed_bin}")
print(f"Reversed Number: {result}")
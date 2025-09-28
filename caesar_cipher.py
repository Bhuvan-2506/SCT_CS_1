def caesar_cipher(text, shift, mode):
    result = ""

    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if 'a' <= char <= 'z':
            start = ord('a')
            new_ord = (ord(char) - start + shift) % 26 + start
            result += chr(new_ord)
        
        elif 'A' <= char <= 'Z':
            start = ord('A')
            new_ord = (ord(char) - start + shift) % 26 + start
            result += chr(new_ord)
        
        else:
            result += char
            
    return result

def main():
    print("--- Caesar Cipher Tool ---")
    
    while True:
        operation = input("Do you want to (E)ncrypt or (D)ecrypt? Enter 'E' or 'D': ").lower()
        if operation in ['e', 'd']:
            mode = 'encrypt' if operation == 'e' else 'decrypt'
            break
        else:
            print("Invalid input. Please enter 'E' or 'D'.")

    message = input(f"Enter the message to {mode}: ")
    
    while True:
        try:
            shift_value = int(input("Enter the shift value (a number): "))
            break
        except ValueError:
            print("Invalid input. Please enter an integer for the shift value.")

    final_text = caesar_cipher(message, shift_value, mode)

    print("-" * 30)
    print(f"Original Text: {message}")
    print(f"Shift Value: {shift_value}")
    print(f"Resulting Text: {final_text}")
    print("-" * 30)

if __name__ == "__main__":
    main()

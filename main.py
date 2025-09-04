from PIL import Image
import os

def encrypt_image(input_path, output_path, key):
    image = Image.open(input_path)
    pixels = list(image.getdata())
    encrypted_pixels = []

    for pixel in pixels:
        # Encrypt each RGB value
        encrypted_pixel = tuple((value * key) % 256 for value in pixel)
        encrypted_pixels.append(encrypted_pixel)

    # Reverse pixels (simple obfuscation)
    encrypted_pixels.reverse()

    # Create and save the encrypted image
    encrypted_image = Image.new(image.mode, image.size)
    encrypted_image.putdata(encrypted_pixels)
    encrypted_image.save(output_path)
    print(f"[+] Encrypted image saved to {output_path}")

def decrypt_image(input_path, output_path, key):
    image = Image.open(input_path)
    pixels = list(image.getdata())
    pixels.reverse()  # Undo the pixel reversal

    decrypted_pixels = []

    try:
        # Calculate modular inverse of key mod 256
        inverse_key = pow(key, -1, 256)
    except ValueError:
        print("[-] Invalid key: modular inverse does not exist. Use a key co-prime with 256.")
        return

    for pixel in pixels:
        decrypted_pixel = tuple((value * inverse_key) % 256 for value in pixel)
        decrypted_pixels.append(decrypted_pixel)

    # Create and save the decrypted image
    decrypted_image = Image.new(image.mode, image.size)
    decrypted_image.putdata(decrypted_pixels)
    decrypted_image.save(output_path)
    print(f"[+] Decrypted image saved to {output_path}")

def main():
    print("=== Image Encryption Tool ===")
    print("1. Encrypt Image")
    print("2. Decrypt Image")
    choice = input("Enter your choice (1/2): ").strip()

    input_path = input("Enter input image path: ").strip()
    output_path = input("Enter output image path: ").strip()

    try:
        key = int(input("Enter encryption key (must be co-prime with 256): ").strip())
    except ValueError:
        print("[-] Invalid key. Must be an integer.")
        return

    if not os.path.exists(input_path):
        print("[-] Input file not found.")
        return

    if choice == '1':
        encrypt_image(input_path, output_path, key)
    elif choice == '2':
        decrypt_image(input_path, output_path, key)
    else:
        print("[-] Invalid choice.")

if __name__ == "__main__":
    main()



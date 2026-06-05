from PIL import Image

def process_image(image_path, key, mode='encrypt'):
    try:
        img = Image.open(image_path)
        pixels = img.load() 
        width, height = img.size
        
        for x in range(width):
            for y in range(height):
                pixel_data = pixels[x, y]
                
                if isinstance(pixel_data, tuple):
                    r = pixel_data[0] ^ key
                    g = pixel_data[1] ^ key
                    b = pixel_data[2] ^ key
                    
                    if len(pixel_data) == 4:
                        pixels[x, y] = (r, g, b, pixel_data[3])
                    else:
                        pixels[x, y] = (r, g, b)
                else:
                    pixels[x, y] = pixel_data ^ key

        output_filename = f"{mode}ed_image.png"
        img.save(output_filename)
        print(f"\n[+] Success! Image saved as: {output_filename}")
        
    except FileNotFoundError:
        print("\n[-] Error: The image file was not found.")
    except Exception as e:
        print(f"\n[-] An error occurred: {e}")

def main():
    print("=== Image Encryption Tool ===")
    while True:
        choice = input("\nDo you want to (E)ncrypt, (D)ecrypt, or (Q)uit? ").strip().upper()
        if choice == 'Q':
            break
        elif choice not in ['E', 'D']:
            continue
            
        image_path = input("Enter the image filename (e.g., test.png): ").strip()
        try:
            key = int(input("Enter an encryption key (Integer 1-255): "))
        except ValueError:
            print("Error: Key must be a whole number.")
            continue
            
        mode_str = 'encrypt' if choice == 'E' else 'decrypt'
        process_image(image_path, key, mode=mode_str)

if __name__ == "__main__":
    main()

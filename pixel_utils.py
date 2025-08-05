from PIL import Image

def encrypt_image_pixels(image: Image.Image, key: int) -> Image.Image:
    encrypted = image.copy()
    pixels = encrypted.load()
    
    for y in range(encrypted.height):
        for x in range(encrypted.width):
            r, g, b = pixels[x, y][:3]
            pixels[x, y] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256
            )
    return encrypted

def decrypt_image_pixels(image: Image.Image, key: int) -> Image.Image:
    decrypted = image.copy()
    pixels = decrypted.load()
    
    for y in range(decrypted.height):
        for x in range(decrypted.width):
            r, g, b = pixels[x, y][:3]
            pixels[x, y] = (
                (r - key) % 256,
                (g - key) % 256,
                (b - key) % 256
            )
    return decrypted

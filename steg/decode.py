from PIL import Image
import stepic

def reveal_message(stego_image):
    img = Image.open(stego_image)
    hidden_message = stepic.decode(img)
    return hidden_message  # already a string

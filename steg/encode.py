from PIL import Image
import stepic

def hide_message(input_image, message, output_image="hidden.png"):
    img = Image.open(input_image)
    encoded_img = stepic.encode(img, message.encode())
    encoded_img.save(output_image)
    return output_image

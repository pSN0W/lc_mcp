from love_utils.calculator import love_game
from love_utils.image_utils import generate_image_for_game

def main():
    text_res, img_res = love_game("Alice", "Bob2345")
    print("Text Results:", text_res)
    print("Image Indices:", img_res)
    img = generate_image_for_game(img_res, img_size=512)
    img.show()  # Display the generated image


if __name__ == "__main__":
    main()

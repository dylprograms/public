from textnode import TextNode, TextType

def main():
    thing = TextNode("the thing", TextType.LINK, "https://www.boot.dev")
    print(thing)

main()

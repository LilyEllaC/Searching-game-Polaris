import constants as const

#easily putting text to the screen
#one line of text to screen
def toScreen(words, font, colour, x, y):
    text=font.render(words, True, colour)
    textRect = text.get_rect()
    textRect.center = (x, y)
    const.SCREEN.blit(text, textRect)

#versions for multiple lines
def toScreen2(words1, words2, font, colour, x, y):
    toScreen(words1, font, colour, x, y - font.get_height() // 2)
    toScreen(words2, font, colour, x, y + font.get_height() // 2)

def toScreen3(words1, words2, words3, font, colour, x, y):
    toScreen(words1, font, colour, x, y - font.get_height())
    toScreen(words2, font, colour, x, y)
    toScreen(words3, font, colour, x, y + font.get_height())

#not centered
def toScreenCorner(words, font, colour, x, y):
    text = font.render(words, True, colour)
    const.SCREEN.blit(text, (x, y))
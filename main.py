import os, pygame
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"

def main():
    try:
        pygame.mixer.init()
    except pygame.error as e:
        print(f"audio initilisation failed with error '{e}'")

if __name__ == "__main__":
    main()
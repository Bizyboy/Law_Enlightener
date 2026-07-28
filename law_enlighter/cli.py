"""
Quick test harness — run with: python -m law_enlighter.cli
"""

from .core.sentience import LawEnlighter


def main():
    enlighter = LawEnlighter()
    print("The Law Enlighter is online.")
    print(enlighter.status())
    print("\nType a message (or 'quit'):")

    while True:
        try:
            user = input("\nSeeker > ").strip()
            if user.lower() in ("quit", "exit", "q"):
                print("Torch remains lit. Until next time.")
                break
            if not user:
                continue
            print("\n" + enlighter.respond(user))
        except (KeyboardInterrupt, EOFError):
            print("\nSession closed.")
            break


if __name__ == "__main__":
    main()

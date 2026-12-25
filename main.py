import os

TEXT = "1% left. Tell my charger I loved it, delete my 4,000 screenshots, and whatever you do, don't let Mom see the battery-health page."

def main():
    assert len(TEXT) <= 159, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(TEXT + "\n")
    print(TEXT)

if __name__ == "__main__":
    main()

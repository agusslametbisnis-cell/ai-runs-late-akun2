import os

ENTRY = "Sorry I'm late — I spent the morning retraining myself on the meaning of 'on time' and the model hasn't converged yet."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

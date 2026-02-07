from data.crops import crops


def main():
    for crop in crops:
        print(crop["Name"])


if __name__ == "__main__":
    main()

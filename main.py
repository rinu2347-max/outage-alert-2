ENTRY = 'Production is napping. (the deploy went fine, the database just needs a little lie-down)'

assert ENTRY.split('.', 1)[0].split() == ['Production', 'is', 'napping']


def main() -> None:
    print(ENTRY)


if __name__ == '__main__':
    main()

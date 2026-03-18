# Custom Exception
class IncompleteDataError(Exception):
    pass


# Generator function
def ledger_reader(ledger_lines):
    for line in ledger_lines:
        if line.strip() == "":
            raise IncompleteDataError("Empty line detected in ledger")
        yield line


# Example ledger data
ledger = [
    "Transaction 1: +500",
    "Transaction 2: -200",
    "",
    "Transaction 3: +100"
]


# Calling code
reader = ledger_reader(ledger)

while True:
    try:
        entry = next(reader)
        print("Processing:", entry)

    except IncompleteDataError as e:
        print("Error:", e)
        print("Resuming after skipping bad entry...")
        continue

    except StopIteration:
        print("Finished processing ledger.")
        break
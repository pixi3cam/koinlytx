import csv

class CsvWriter:
    """
    A writer class to write transactions to a CSV file.
    """
    def __init__(self, filename):
        """
        Initializes the CsvWriter.
        Args:
            filename: The name of the output CSV file.
        """
        self.filename = filename
        self.file = open(self.filename, 'w', newline='', encoding='utf-8')
        self.writer = None
        self.header = []

    def write_transaction(self, transaction):
        """
        Writes a single transaction to the CSV file.
        Args:
            transaction: A flattened transaction dictionary.
        """
        if not self.writer:
            self.header = list(transaction.keys())
            self.writer = csv.DictWriter(self.file, fieldnames=self.header)
            self.writer.writeheader()

        # Ensure all header keys are present in the transaction, filling with empty strings if not
        row = {key: transaction.get(key, '') for key in self.header}
        self.writer.writerow(row)

    def close(self):
        """
        Closes the output file.
        """
        self.file.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

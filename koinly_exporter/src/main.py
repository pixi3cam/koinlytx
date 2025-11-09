import argparse
from koinly_exporter.client import KoinlyClient
from koinly_exporter.processing import flatten_transaction
from koinly_exporter.writer import CsvWriter

def main():
    """
    Main function to run the Koinly exporter.
    """
    parser = argparse.ArgumentParser(description="Export Koinly transactions to a CSV file.")
    parser.add_argument("--auth-token", required=True, help="Your Koinly authentication token.")
    parser.add_argument("--portfolio-token", required=True, help="Your Koinly portfolio token.")
    parser.add_argument("--csrf-token", required=True, help="Your Koinly CSRF token.")

    args = parser.parse_args()

    print("Initializing Koinly client...")
    client = KoinlyClient(
        auth_token=args.auth_token,
        portfolio_token=args.portfolio_token,
        csrf_token=args.csrf_token,
    )

    output_filename = "transactions.csv"
    print(f"Fetching transactions and writing to {output_filename}...")

    transaction_count = 0
    with CsvWriter(output_filename) as writer:
        for transaction in client.get_transactions():
            flattened_tx = flatten_transaction(transaction)
            writer.write_transaction(flattened_tx)
            transaction_count += 1

    print(f"Successfully exported {transaction_count} transactions to {output_filename}.")

if __name__ == "__main__":
    main()

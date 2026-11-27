
import json

from scanner.scanner_engine import (
    SQLInjectionScanner,
    ScanError
)


# Configure your local authorized testing application

TARGET_URL = "http://127.0.0.1:8080/search"

SCAN_MODE = "GET"

GET_PARAMETERS = {
    "id": "1",
    "category": "books"
}

POST_PARAMETERS = {
    "username": "student",
    "search": "test"
}


def main():

    scanner = SQLInjectionScanner()

    try:

        if SCAN_MODE == "GET":

            result = scanner.scan(
                target_url=TARGET_URL,
                method="GET",
                parameters=GET_PARAMETERS
            )

        elif SCAN_MODE == "POST":

            result = scanner.scan(
                target_url=TARGET_URL,
                method="POST",
                parameters=POST_PARAMETERS
            )

        else:

            raise ValueError(
                "SCAN_MODE must be GET or POST."
            )

        print("\nSQL INJECTION SCAN RESULTS")
        print("=" * 40)

        print(
            json.dumps(
                result,
                indent=4
            )
        )

    except (ScanError, ValueError) as error:

        print(f"\nScan failed: {error}")

    finally:

        scanner.close()


if __name__ == "__main__":
    main()

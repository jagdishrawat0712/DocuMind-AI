from pathlib import Path

from services.document_processor import process_document


def main():

    pdf_path = Path("uploads/HR-Policy.pdf")
    

    stats = process_document(pdf_path)

    print("\n" + "=" * 60)
    print("DOCUMENT PROCESSING COMPLETED")
    print("=" * 60)

    for key, value in stats.items():
        print(f"{key.capitalize():<12}: {value}")


if __name__ == "__main__":
    main()
    
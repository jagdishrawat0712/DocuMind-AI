from services.rag_pipeline import ask


def main():

    print("=" * 80)
    print("DocuMind AI")
    print("=" * 80)

    while True:

        query = input("\nQuestion (type 'exit' to quit): ")

        if query.lower() == "exit":
            break

        answer = ask(query)

        print("\nAnswer:\n")
        print(answer)


if __name__ == "__main__":
    main()
    
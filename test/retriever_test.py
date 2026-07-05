from services.retriever import retrieve


def main():

    query = "What is employment contract?"

    context = retrieve(query)

    print("=" * 100)
    print("RETRIEVED CONTEXT")
    print("=" * 100)

    print(context)


if __name__ == "__main__":
    main()
    
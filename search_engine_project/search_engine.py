import os
import string


DOCUMENTS_FOLDER = "documents"


def clean_text(text):
    """
    Czyści tekst:
    - zamienia litery na małe
    - usuwa znaki interpunkcyjne
    - dzieli tekst na słowa
    """
    text = text.lower()

    for char in string.punctuation:
        text = text.replace(char, " ")

    words = text.split()
    return words


def load_documents(folder):
    """
    Wczytuje wszystkie pliki .txt z folderu documents.
    Zwraca słownik:
    {
        "nazwa_pliku.txt": "treść pliku"
    }
    """
    documents = {}

    if not os.path.exists(folder):
        print(f"Folder '{folder}' nie istnieje.")
        return documents

    for filename in os.listdir(folder):
        if filename.endswith(".txt"):
            path = os.path.join(folder, filename)

            with open(path, "r", encoding="utf-8") as file:
                content = file.read()
                documents[filename] = content

    return documents


def create_index(documents):
    """
    Tworzy indeks słów.
    Indeks mówi, w których dokumentach występuje dane słowo.

    Przykład:
    {
        "python": {"python.txt": 1},
        "github": {"github.txt": 2}
    }
    """
    index = {}

    for filename, content in documents.items():
        words = clean_text(content)

        for word in words:
            if word not in index:
                index[word] = {}

            if filename not in index[word]:
                index[word][filename] = 0

            index[word][filename] += 1

    return index


def search(query, index):
    """
    Szuka dokumentów pasujących do zapytania.
    Im więcej razy słowa z zapytania występują w dokumencie,
    tym wyższy wynik.
    """
    query_words = clean_text(query)
    results = {}

    for word in query_words:
        if word in index:
            for filename, count in index[word].items():
                if filename not in results:
                    results[filename] = 0

                results[filename] += count

    sorted_results = sorted(
        results.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_results


def show_results(results, documents):
    """
    Pokazuje wyniki wyszukiwania.
    """
    if not results:
        print("Brak wyników.")
        return

    print("\nWyniki wyszukiwania:")

    for position, (filename, score) in enumerate(results, start=1):
        preview = documents[filename][:120].replace("\n", " ")

        print(f"\n{position}. {filename}")
        print(f"   Wynik dopasowania: {score}")
        print(f"   Podgląd: {preview}...")


def main():
    print("=== SIMPLE SEARCH ENGINE ===")

    documents = load_documents(DOCUMENTS_FOLDER)

    if not documents:
        print("Brak dokumentów do wyszukiwania.")
        return

    index = create_index(documents)

    print(f"Wczytano dokumenty: {len(documents)}")
    print("Wpisz szukaną frazę albo 'koniec', aby zakończyć.\n")

    while True:
        query = input("Szukaj: ")

        if query.lower() == "koniec":
            print("Zamykam wyszukiwarkę.")
            break

        if query.strip() == "":
            print("Nie wpisano zapytania.")
            continue

        results = search(query, index)
        show_results(results, documents)


if __name__ == "__main__":
    main()
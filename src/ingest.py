import os 

def load_evidence(evidence_folder):
    documents = [] 

    for filename in os.listdir(evidence_folder):
        if filename.endswith(".txt"):
            file_path = os.path.join(evidence_folder, filename)

            with open(file_path, "r", encoding="utf-8") as file:
                text = file.read()

            document = {
                "content": text,
                "source": filename
            }

            documents.append(document)

    return documents


if __name__ == "__main__":
    evidence_path = "evidence"
    loaded_documents = load_evidence(evidence_path)

    print("Sample loaded document:\n")
    print(loaded_documents[1])

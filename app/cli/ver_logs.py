from pymongo import MongoClient


def main():
    client = MongoClient("mongodb://localhost:27017")
    db = client["seguradora_sprint4"]

    print("📜 Últimos logs registrados:")
    for log in db.logs.find().sort("ts", -1).limit(10):
        print(f"[{log['ts']}] {log['acao'].upper()} - {log['entidade']} -> {log['payload']}")


if __name__ == "__main__":
    main()

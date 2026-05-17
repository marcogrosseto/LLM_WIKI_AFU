import argparse
import sys

from llm.config.settings import load_settings


def main():
    parser = argparse.ArgumentParser(prog="llm-wiki")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("ingest")
    sub.add_parser("build-index")

    query_parser = sub.add_parser("query")
    query_parser.add_argument("question", type=str)

    args = parser.parse_args()

    try:
        settings = load_settings()

        if args.command == "ingest":
            from llm.ingest.ingest import IngestionEngine
            IngestionEngine(settings).run()

        elif args.command == "build-index":
            from llm.index.build_index import IndexBuilder
            IndexBuilder(settings).run()

        elif args.command == "query":
            from llm.query.query import QueryEngine
            result = QueryEngine(settings).ask(args.question)
            print(result)

        else:
            parser.error(f"Comando non supportato: {args.command}")

    except FileNotFoundError as exc:
        print(f"[ERRORE] File non trovato: {exc}", file=sys.stderr)
        sys.exit(1)

    except ImportError as exc:
        print(f"[ERRORE] Modulo non disponibile o import fallito: {exc}", file=sys.stderr)
        sys.exit(1)

    except Exception as exc:
        print(f"[ERRORE] Eccezione non gestita: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

from summarizer.loader import load_document
from summarizer.cleaner import clean_text
from summarizer.validator import is_valid_document
from summarizer.prompt import SUMMARY_PROMPT
from summarizer.ai_engine import summarize
from summarizer.output_writer import save_summary


def main():
    document = load_document("document/sample.txt")
    cleaned = clean_text(document)

    if not is_valid_document(cleaned):
        print("Document too short to summarize.")
        return

    summary = summarize(cleaned, SUMMARY_PROMPT)
    save_summary(summary, "output/summary.txt")

    print("Summary saved successfully!")


if __name__ == "__main__":
    main()
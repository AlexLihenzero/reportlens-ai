def save_summary(summary, output_file):
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(summary)
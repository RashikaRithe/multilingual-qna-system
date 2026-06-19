import pandas as pd

def save_excel(english, hindi, marathi, output_file):

    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

        pd.DataFrame(
            english,
            columns=["Question", "Answer"]
        ).to_excel(
            writer,
            sheet_name="English",
            index=False
        )

        pd.DataFrame(
            hindi,
            columns=["Question", "Answer"]
        ).to_excel(
            writer,
            sheet_name="Hindi",
            index=False
        )

        pd.DataFrame(
            marathi,
            columns=["Question", "Answer"]
        ).to_excel(
            writer,
            sheet_name="Marathi",
            index=False
        )

    print("Excel file saved successfully!")
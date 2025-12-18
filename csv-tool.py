# Class which provides methods and classes for pruning CSV tables, and formatting
# them into LaTeX longtblr tables.

import csv
import code

class CSV:
    @staticmethod
    def get_fieldnames(filename: str):
        """Given the name of a CSV file in the local directory, returns its
        field names.
        """
        with open(filename, "r") as csv_file:
            csv_dict_reader = csv.DictReader(csv_file)
            return csv_dict_reader.fieldnames

    @staticmethod
    def prune_csv(source_file: str,
                  field_names: list[str],
                  dest_file: str = ""):
        """Given a source CSV file, a list of field names, and an optional
        destination file, writes only those columns to the destination file.
        """
        if dest_file == "":
            dest_file = source_file.removesuffix(".csv") + "-pruned.csv"
        with open(source_file, "r") as source_csv, open(dest_file, "w")\
        as dest_csv:
            csv_dict_reader = csv.DictReader(source_csv)
            csv_writer = csv.writer(dest_csv)
            csv_writer.writerow(field_names)
            for entry in csv_dict_reader:
                row_values = []
                for name in field_names:
                    row_values.append(entry[name])
                csv_writer.writerow(row_values)

        print(f"wrote pruned CSV to {dest_file}")

    @staticmethod
    def convert_csv_to_table(filename: str):
        """Converts a given CSV file to a LaTeX longtblr table.
        """
        with open(filename, "r") as csv_file:
            csv_dict_reader = csv.DictReader(csv_file)
            csv_reader = csv.reader(csv_file)
            fields = csv_dict_reader.fieldnames or [""]
            num_of_field = len(fields)

            longtblr_metadata =\
            ("\\begin{longtblr}[\n" +
            "    caption = {},\n" +
            "    label = {tab:},\n" +
            "  ]{\n" +
            "    width = \\linewidth,\n" +
            "    colspec = {|" + ("X|" * num_of_field) + "},\n" +
            "    rowhead = 1,\n" +
            "    hlines,\n" +
            "    row{even} = {gray9},\n" +
            "    row{1} = {olive9},\n" +
            "  }")

            longtblr_header_line =\
            (" & ".join([("\\textbf{" + str(x).replace("\\", "\\\\") + "}")  for x in fields]) + " \\\\\n")

            longtblr_content_lines = []

            for entry in csv_reader:
                modified_entry = [("\\EscVerb{" + str(x).replace("\\", "\\\\") + "}") for x in entry]

                longtblr_content_lines.append(
                    " & ".join(modified_entry) + " \\\\\n"
                )

            longtblr_text = (longtblr_metadata +
            longtblr_header_line +
            "".join(longtblr_content_lines) +
            "\n\\end{longtblr}"
            )

            print(longtblr_text)
    @staticmethod
    def filter_csv(source_file: str,
                   column: str,
                   keywords: list[str],
                   dest_file: str = ""):
        """Given a source CSV file, a list of field names, and an optional
        destination file, writes only those columns to the destination file.
        """
        if dest_file == "":
            dest_file = source_file.removesuffix(".csv") + "-filtered.csv"
        with open(source_file, "r") as source_csv, open(dest_file, "w")\
        as dest_csv:
            csv_dict_reader = csv.DictReader(source_csv)
            csv_writer = csv.writer(dest_csv)
            field_names = CSV.get_fieldnames(source_file) or ""
            csv_writer.writerow(field_names)
            for entry in csv_dict_reader:
                if not False in [
                    keyword in entry[column] for keyword in keywords
                ]:
                    row_values = []
                    for name in field_names:
                        row_values.append(entry[name])
                    csv_writer.writerow(row_values)




if __name__ == "__main__":
    print("##### LaTeX CSV Tools #####")
    print("##### (c) Oscar Topliss 2025 #####")
    print("Try 'help(CSV)' for a list of functions")
    code.interact(local=locals())

import csv
import json

class DataExporter:
    """A class to handle exporting data to different file formats."""
    
    def __init__(self, filename_base):
        self.filename_base = filename_base

    def export_to_txt(self, data):
        """Exports a dictionary of data to a TXT file."""
        filename = f"{self.filename_base}.txt"
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                for key, value in data.items():
                    file.write(f"{key}: {value}\n")
            return f"Successfully exported to {filename}"
        except Exception as e:
            return f"Error exporting to TXT: {e}"

    def export_to_csv(self, data):
        """Exports a dictionary of data to a CSV file."""
        filename = f"{self.filename_base}.csv"
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(["Key", "Value"]) # Headers
                for key, value in data.items():
                    writer.writerow([key, value])
            return f"Successfully exported to {filename}"
        except Exception as e:
            return f"Error exporting to CSV: {e}"

    def export_to_json(self, data):
        """Exports a dictionary of data to a JSON file."""
        filename = f"{self.filename_base}.json"
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4)
            return f"Successfully exported to {filename}"
        except Exception as e:
            return f"Error exporting to JSON: {e}"
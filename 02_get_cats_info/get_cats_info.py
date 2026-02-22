from typing import TypedDict, List

class Pet(TypedDict):
    id: str
    name: str
    age: str

def get_data_from_file(path: str) -> List[str]:
    """
    Reads file and returns non-empty lines.
    Raises:
        FileNotFoundError
        PermissionError
        OSError
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]

        if not lines:
            raise ValueError("File is empty.")

        return lines

    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {path}")
    except PermissionError:
        raise PermissionError(f"No permission to read file: {path}")
    except OSError as e:
        raise OSError(f"File reading error: {e}")

def get_cats_info(path:str)-> List[Pet]:
    """
        Reads a text file containing information about cats and
        returns a list of dictionaries with structured data.

        Each line in the file must be in the format:
            "id,name,age"

        Parameters:
            path (str): Path to the text file containing cat records.

        Returns:
            List[Pet]: A list of dictionaries where each dictionary
                       contains the keys:
                       - "id" (str): unique cat identifier
                       - "name" (str): cat's name
                       - "age" (str): cat's age

        Raises:
            FileNotFoundError: If the file does not exist.
            PermissionError: If there is no permission to read the file.
            OSError: If an error occurs during file reading.
            ValueError: If the file is empty or a line has an invalid format.
        """
    data = get_data_from_file(path)
    cats_info: List[Pet] = []
    for line_number, line in enumerate(data, start=1):
        parts = line.split(",")
        cat_id, name, age = parts

        if len(parts) != 3:
            raise ValueError(f"Invalid format in line {line_number}: {line}")

        cat: Pet = {
            "id": cat_id,
            "name": name,
            "age": age,
        }

        cats_info.append(cat)

    return cats_info

if __name__ == "__main__":
    cats_info = get_cats_info("./cats_file.txt")
    print(cats_info)
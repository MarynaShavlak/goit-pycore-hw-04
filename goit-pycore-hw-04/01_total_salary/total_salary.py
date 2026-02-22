from typing import List, Tuple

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

def get_salary_list(lines: List[str]) -> List[float]:
    """
        Extracts salary values from a list of strings.

        Each string must be in the format:
            "Name,SALARY"

        Parameters:
            lines (List[str]): List of non-empty strings representing
                               developer names and their salaries.

        Returns:
            List[float]: A list of salary values converted to float.

        Raises:
            ValueError: If a line does not contain exactly two comma-separated values
                        or if the salary value cannot be converted to float.
        """
    salaries = []

    for line in lines:
        parts = line.split(",")
        if len(parts) != 2:
            raise ValueError(f"Invalid line format: {line}")

        salaries.append(float(parts[1]))

    return salaries

def calculate_statistics(salaries: List[float]) -> Tuple[float, float]:
    """
    Calculates total and average salary.
    Raises:
        ValueError if salary list is empty.
    """
    if not salaries:
        raise ValueError("No salary data to calculate statistics.")

    total = sum(salaries)
    average = total / len(salaries)

    return total, average

def format_money(value: float) -> str:
    """
        Formats a numeric value for financial display.

        - Rounds the value to 2 decimal places.
        - If the rounded value has no fractional part (e.g., 6000.0),
          it is returned as an integer string ("6000").
        - Otherwise, it is returned as a string with exactly two
          decimal places (e.g., "3333.33", "1000.50").

        Parameters:
            value (float): The numeric value to format.

        Returns:
            str: A formatted string representation of the value
                 suitable for financial output.
        """
    rounded = round(value, 2)

    if rounded.is_integer():
        return str(int(rounded))

    return f"{rounded:.2f}"

def total_salary(path:str)-> tuple[float, float]:
    """
       Main function that coordinates salary calculation.
       """
    data = get_data_from_file(path)
    salaries = get_salary_list(data)
    return calculate_statistics(salaries)

if __name__ == "__main__":
    total, average = total_salary("./salary_file.txt")
    print(
        f"Загальна сума заробітної плати: {format_money(total)}, "
        f"Середня заробітна плата: {format_money(average)}"
    )

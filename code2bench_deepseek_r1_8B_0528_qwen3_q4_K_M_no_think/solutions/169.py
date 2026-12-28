from typing import Union

def preprocess_operands(operand: str) -> Union[int, float, str]:
    try:
        # First try to convert to integer
        return int(operand)
    except ValueError:
        try:
            # Then try to convert to float
            return float(operand)
        except ValueError:
            # If both conversions fail, return the original string
            return operand
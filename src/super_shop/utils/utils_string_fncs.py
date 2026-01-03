# ======================================================================================================
#                                         STRING CONVERSIONS
# ======================================================================================================
def to_string(value) -> str:
    """
    Convert the input to a string (if it's not already a string).
    Args:
        value (Any): The input value of any type that you want to convert to a string.
    Returns:
        str: The input value as a string. If the input is already a string, it is returned unchanged; 
             otherwise, the input is converted to its string representation using `str()`.
    Example:
        >>> to_string(123)
        '123'
        >>> to_string("Hello")
        'Hello'
    """
    if not isinstance(value, str):
        return str(value)
    return value

# ======================================================================================================
#                                           STRING CHECKS
# ======================================================================================================
def is_integer_string(value) -> bool:
    """
    Check whether the input (string) is an integer: a number without a decimal point.
    
    Warning: Numbers like 10.0 will not be considered integers because they contain a decimal point even if they only have zeros after the decimal point.
    Args:
        value (Any): Input value of any type.
    Returns:
        bool: True if the input is an integer; otherwise, False.
    """
    try:
        # Convert 'value' to string if it's not already a string
        if not isinstance(value, str):
            value = str(value)
        # Handle signs
        if value.startswith(("+", "-")):  
            value = value[1:]
        return value.isdigit()
    except:
        return False

def is_number_string(value) -> bool:
    """
    Check whether the input (string) is a number (float).
    Args:
        value (Any): Input value of any type.
    Returns:
        bool: True if the input is a number; otherwise, False.
    """
    try:
        # Convert 'value' to string if it's not already a string
        if not isinstance(value, str):
            value = str(value)
        # Try to convert value to float
        value = float(value)
        return True
    except ValueError:
        return False


def is_decimal_string(value) -> bool:
    """
    Check whether the input (string) is a decimal number (a number containing a decimal point).
    
    Warning: Numbers like 10.0 will not be considered decimal numbers even if they contain a decimal point, because they only contain zeros after the decimal point.    
    Args:
        value (Any): Input value of any type.
    Returns:
        bool: True if the input is a decimal number; otherwise, False.
    """
    try: 
        # Convert 'value' to string if it's not already a string
        if not isinstance(value, str):
            value = str(value)
        num = float(value)
        # Check if it has a fractional part
        return not num.is_integer()
    except:
        return False
# --------------------------------------------
def is_string(value) -> bool:
    """
    Check if any input is a string.
    Args:
        value (Any): Input value of any type.
    Returns:
        bool: True if the input is a string; otherwise, False.
    """
    try:
        if isinstance(value, str):
            return True
        return False
    except:
        return False
    
def is_integer(value) -> bool:
    """
    Check if any input is an integer.
    Args:
        value (Any): Input value of any type.
    Returns:
        bool: True if the input is integer; otherwise, False.
    """
    try:
        if isinstance(value, int):
            return True
        return False
    except:
        return False

def is_number(value) -> bool:
    """
    Check whether the input is a number (float).
    Args:
        value (Any): Input value of any type.
    Returns:
        bool: True if the input is a number; otherwise, False.
    """
    try:
        # Try to convert value to float
        value = float(value)
        return True
    except ValueError:
        return False
# --------------------------------------------



if __name__ == "__main__":
    # print(is_number_string(2.66))
    # print(is_decimal_string(20.32))
    # print(is_integer_string("5.0"))
    #---
    print(is_string(""))
    # print(is_integer(None))

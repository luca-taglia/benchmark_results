def _int_to_text(num: int) -> str:
    """
    Helper function to convert an integer to its English text representation.
    
    This function recursively converts an integer into its corresponding English text form. 
    It handles numbers from 0 up to billions, including special cases for numbers less than 20, 
    tens, hundreds, thousands, millions, and billions. The function uses predefined lists for 
    ones and tens to map numbers to their word equivalents.
    
    Args:
        num (int): The integer to be converted to text. Must be a non-negative integer.
        
    Returns:
        str: The English text representation of the input integer.
        
    Examples:
        >>> _int_to_text(5)
        'five'
        >>> _int_to_text(15)
        'fifteen'
        >>> _int_to_text(42)
        'forty two'
        >>> _int_to_text(123)
        'one hundred twenty three'
        >>> _int_to_text(2023)
        'two thousand twenty three'
        >>> _int_to_text(1000000)
        'one million'
    """
    ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", 
             "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    
    if num == 0:
        return "zero"
        
    def convert_below_thousand(n):
        if n < 10:
            return ones[n]
        elif n < 20:
            return teens[n - 10]
        elif n < 100:
            a, b = divmod(n, 10)
            if b == 0:
                return tens[a]
            else:
                return tens[a] + " " + ones[b]
        else:
            a, b = divmod(n, 100)
            if b == 0:
                return ones[a] + " hundred"
            else:
                return ones[a] + " hundred " + convert_below_thousand(b)
    
    def convert(n):
        if n < 1000:
            return convert_below_thousand(n)
        else:
            # Handle thousands and above
            parts = []
            # Break the number into chunks of 3 digits (thousands, millions, billions)
            num_str = str(n)
            length = len(num_str)
            for i in range(0, length, 3):
                chunk = int(num_str[i:i+3])
                if chunk > 0:
                    parts.append(convert(chunk) + " " + ["", "thousand", "million"][length - i - 1 // 3])
            return " ".join(parts).strip()
    
    return convert(num)
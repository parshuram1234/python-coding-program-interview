""" Python Program: String Compression
>>> String Compression is a technique used to reduce the length of a string by replacing
consecutive repeated characters with the character followed by its count."""

def string_compress(s):

    # Check whether the string is empty
    if not s:
        return None

    # Initialize the result variable
    result = ""
    count = 1

    # Start the for loop
    for i in range(1, len(s)):
        # Compare current and previous characters
        if s[i] == s[i - 1]:
            count += 1
        else:
            # Add character and count to result
            result += s[i - 1] + str(count)
            count = 1

    # Handle the last character group
    result += s[-1] + str(count)

    return result

text = "aaaabb"
print(string_compress(text))
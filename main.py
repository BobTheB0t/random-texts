import random
import string

def generate_random_text(length=100):
    """
    Generates a random text of specified length.
    
    Args:
        length (int): The desired length of the random text. Default is 100.
    
    Returns:
        str: A random text of the specified length.
    """
    # Define the characters that can be used in the random text
    characters = string.ascii_letters + string.digits + string.punctuation + ' '
    
    # Generate the random text
    random_text = ''.join(random.choice(characters) for _ in range(length))
    
    return random_text

def save_to_file(text, filename='random_text.txt'):
    """
    Saves the given text to a file.
    
    Args:
        text (str): The text to be saved.
        filename (str): The name of the file to save the text to. Default is 'random_text.txt'.
    
    Returns:
        None
    """
    try:
        with open(filename, 'w') as file:
            file.write(text)
        print(f"Text saved to {filename}")
    except Exception as e:
        print(f"Error saving text to file: {e}")

def main():
    """
    Main function to generate random text and save it to a file.
    """
    try:
        # Get the desired length of the random text from the user
        length = int(input("Enter the desired length of the random text (default is 100): ") or 100)
        
        # Generate the random text
        random_text = generate_random_text(length)
        
        # Print the generated text
        print("Generated Random Text:")
        print(random_text)
        
        # Save the text to a file
        save_to_file(random_text)
    
    except ValueError:
        print("Invalid input. Please enter a valid integer for the length.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
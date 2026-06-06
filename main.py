import random
import string
from typing import List, Optional

class RandomTextGenerator:
    """
    A class to generate random texts with customizable parameters.
    """

    def __init__(self, min_length: int = 10, max_length: int = 50, 
                 include_digits: bool = True, include_punctuation: bool = True):
        """
        Initialize the RandomTextGenerator with default parameters.

        Args:
            min_length (int): Minimum length of the generated text.
            max_length (int): Maximum length of the generated text.
            include_digits (bool): Whether to include digits in the text.
            include_punctuation (bool): Whether to include punctuation in the text.
        """
        self.min_length = min_length
        self.max_length = max_length
        self.include_digits = include_digits
        self.include_punctuation = include_punctuation
        self._validate_parameters()

    def _validate_parameters(self) -> None:
        """
        Validate the initialization parameters to ensure they are valid.
        """
        if self.min_length < 1:
            raise ValueError("Minimum length must be at least 1")
        if self.min_length > self.max_length:
            raise ValueError("Minimum length cannot be greater than maximum length")

    def generate_text(self, length: Optional[int] = None) -> str:
        """
        Generate a random text with the specified length or a random length within the configured range.

        Args:
            length (Optional[int]): Specific length for the text. If None, a random length is chosen.

        Returns:
            str: The generated random text.
        """
        if length is None:
            length = random.randint(self.min_length, self.max_length)
        elif length < self.min_length or length > self.max_length:
            raise ValueError(f"Length must be between {self.min_length} and {self.max_length}")

        # Define character sets based on configuration
        characters = string.ascii_letters
        if self.include_digits:
            characters += string.digits
        if self.include_punctuation:
            characters += string.punctuation

        # Generate random text
        return ''.join(random.choice(characters) for _ in range(length))

    @staticmethod
    def generate_paragraphs(num_paragraphs: int, min_sentences: int = 3, max_sentences: int = 7, 
                            sentence_length: int = 15) -> List[str]:
        """
        Generate a list of random paragraphs, each containing a random number of sentences.

        Args:
            num_paragraphs (int): Number of paragraphs to generate.
            min_sentences (int): Minimum number of sentences per paragraph.
            max_sentences (int): Maximum number of sentences per paragraph.
            sentence_length (int): Average length of each sentence.

        Returns:
            List[str]: A list of generated paragraphs.
        """
        generator = RandomTextGenerator(sentence_length, sentence_length * 2)
        paragraphs = []

        for _ in range(num_paragraphs):
            sentences = []
            num_sentences = random.randint(min_sentences, max_sentences)
            for _ in range(num_sentences):
                sentence = generator.generate_text(sentence_length)
                sentences.append(sentence.capitalize())
            paragraphs.append('. '.join(sentences) + '.')

        return paragraphs

def main() -> None:
    """
    Main function to demonstrate the usage of RandomTextGenerator.
    """
    try:
        # Example usage
        generator = RandomTextGenerator(min_length=20, max_length=100)
        print("Random Text:", generator.generate_text())
        
        paragraphs = RandomTextGenerator.generate_paragraphs(3)
        for i, paragraph in enumerate(paragraphs, 1):
            print(f"Paragraph {i}:\n{paragraph}\n")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
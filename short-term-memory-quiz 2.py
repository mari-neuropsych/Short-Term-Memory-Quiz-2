import random
import time


def memory_quiz(sequence_length=5):
    print("Welcome to the Short-Term Memory Quiz!")
    input("Press Enter when you are ready...")

    # Generate a random sequence of numbers
    sequence = [random.randint(0, 9) for _ in range(sequence_length)]
    print("Memorize this sequence:")
    print(sequence)

    time.sleep(3)  # Show the sequence for 3 seconds
    print("\n" * 50)  # Clear screen by printing new lines

    user_input = input("Enter the sequence separated by spaces: ")
    user_sequence = [int(num) for num in user_input.split()]

    correct = user_sequence == sequence
    print(f"Original sequence: {sequence}")
    print(f"Your sequence:     {user_sequence}")
    print("Correct!" if correct else "Incorrect.")


if __name__ == "__main__":
    memory_quiz()

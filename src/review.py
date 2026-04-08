import os
from dotenv import load_dotenv
import argparse
from src.file_reader import read_target
from src.report_writer import save_report, print_report
from anthropic import Anthropic 


load_dotenv()
anhropic_api_key = os.getenv("ANTHROPIC_API_KEY")
skill_path = os.getenv("SKILL_PATH")
if not skill_path:
    raise ValueError("SKILL_PATH environment variable is not set. Please set it to the path of your skill file.")


def load_skill(skill_path: str) -> str:
    """
    load the skill from the given skill_path from your local directory. 
    It should return the skill content as a string.
    If the skill cannot be loaded, it should raise an error.
    """
    if not os.path.exists(skill_path):
        print(f"[Reviewer] Error: Skill file not found at path '{skill_path}'")
        raise FileNotFoundError("Skill file not found")

    with open(skill_path, "r") as f:
        return f.read()

def build_user_message(code_files: dict) -> str:
    """
    Builds the user message for the code review based on the provided code files.
    If the code files are empty, it should raise an error.
    it should return the user message as a string which will be used to prompt the model for the review.
    """
    if not code_files:
        raise ValueError("Code files cannot be empty")

    message = "Please review the following code:\n"
    for filename, content in code_files.items():
        message += f"\n------- File: {filename} ------\n{content}\n"

    return message

def run_review(target: str, save: bool) -> None:
    """
    Runs the code review process for the specified target.
    If save is True, the review results will be saved to a file. 
    If save is False, the review results will be displayed on console as a message.
    If the target is invalid or the review process fails, it should raise an error.
    """
    try:
            
        # lets load the skill
        skill = load_skill(skill_path)

        # lets read the target code files
        code_files = read_target(target)

        # build the user message for the review
        user_message = build_user_message(code_files)

        # lets create an instance of the Anthropic client
        client = Anthropic(api_key=anhropic_api_key)

        # lets run the review using the skill and the user message
        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=4096,
            system = skill,
            messages=[
                {"role": "user", "content": user_message}
            ]
        )
        review = response.content[0].text.strip()
        # save or print the review based on the save flag
        if save:
            save_report(review,target)
        else:
            print_report(review)

    except FileNotFoundError as e:
        print(f"[Reviewer] Error: {e}")
    except ValueError as e:
        print(f"[Reviewer] Error: {e}")
    except Exception as e:
        print(f"[Reviewer] Unexpected error occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="file or directory to review")  # fill in
    parser.add_argument("target", help="Path to the file or directory to review")
    parser.add_argument("--save", action="store_true", help="Save the review results to a file")
    args = parser.parse_args()
    run_review(args.target, args.save)

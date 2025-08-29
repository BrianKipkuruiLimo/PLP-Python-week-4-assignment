import os
import sys
from datetime import datetime

def create_sample_file():
    """Create a sample text file for demonstration purposes."""
    sample_content = """Welcome to Python File Processing!
This is line 2 of our sample file.
Python makes file handling simple and powerful.
Error handling ensures our programs are robust.
This is the final line of our sample file."""
    
    try:
        with open("sample_input.txt", "w") as file:
            file.write(sample_content)
        print("✅ Sample file 'sample_input.txt' created successfully!")
        return True
    except IOError as e:
        print(f"❌ Error creating sample file: {e}")
        return False

def read_and_modify_file(input_filename, output_filename):
    """
    Read a file and create a modified version in a new file.
    
    Modifications applied:
    - Add line numbers
    - Convert to uppercase
    - Add timestamp header
    - Count words and characters
    """
    try:
        # Read the original file
        with open(input_filename, 'r') as input_file:
            lines = input_file.readlines()
        
        print(f"✅ Successfully read {len(lines)} lines from '{input_filename}'")
        
        # Process and modify content
        modified_content = []
        modified_content.append(f"=== MODIFIED FILE ===\n")
        modified_content.append(f"Original file: {input_filename}\n")
        modified_content.append(f"Modified on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        modified_content.append(f"Total lines: {len(lines)}\n")
        modified_content.append("=" * 50 + "\n\n")
        
        word_count = 0
        char_count = 0
        
        for i, line in enumerate(lines, 1):
            # Count words and characters
            words_in_line = len(line.split())
            word_count += words_in_line
            char_count += len(line.strip())
            
            # Modify the line: add line number and convert to uppercase
            modified_line = f"Line {i:02d}: {line.strip().upper()}\n"
            modified_content.append(modified_line)
        
        # Add statistics at the end
        modified_content.append("\n" + "=" * 50 + "\n")
        modified_content.append("STATISTICS:\n")
        modified_content.append(f"Total words: {word_count}\n")
        modified_content.append(f"Total characters: {char_count}\n")
        modified_content.append(f"Average words per line: {word_count/len(lines):.1f}\n")
        
        # Write the modified content to new file
        with open(output_filename, 'w') as output_file:
            output_file.writelines(modified_content)
        
        print(f"✅ Successfully created modified file '{output_filename}'")
        print(f"📊 Statistics: {len(lines)} lines, {word_count} words, {char_count} characters")
        
        return True
        
    except FileNotFoundError:
        print(f"❌ Error: File '{input_filename}' not found!")
        print("💡 Make sure the file exists and the path is correct.")
        return False
    
    except PermissionError:
        print(f"❌ Error: Permission denied accessing '{input_filename}'")
        print("💡 Check if you have read permissions for the file.")
        return False
    
    except IOError as e:
        print(f"❌ Error reading/writing file: {e}")
        return False
    
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def display_file_content(filename):
    """Display the content of a file with error handling."""
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(f"\n📄 Content of '{filename}':")
            print("-" * 50)
            print(content)
            print("-" * 50)
        return True
    
    except FileNotFoundError:
        print(f"❌ Error: File '{filename}' not found!")
        return False
    
    except PermissionError:
        print(f"❌ Error: Permission denied reading '{filename}'")
        return False
    
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return False

def get_valid_filename(prompt, check_exists=True):
    """Get a valid filename from user with error checking."""
    while True:
        try:
            filename = input(prompt).strip()
            
            if not filename:
                print("❌ Filename cannot be empty. Please try again.")
                continue
            
            if check_exists:
                if not os.path.exists(filename):
                    response = input(f"⚠️  File '{filename}' doesn't exist. Try again? (y/n): ").lower()
                    if response != 'y':
                        return None
                    continue
                
                if not os.path.isfile(filename):
                    print(f"❌ '{filename}' is not a valid file.")
                    continue
            
            return filename
            
        except KeyboardInterrupt:
            print("\n🚫 Operation cancelled by user.")
            return None
        except Exception as e:
            print(f"❌ Error: {e}")

def main():
    """Main program with comprehensive error handling."""
    print("🐍 Python File Read & Write Challenge with Error Handling 🐍")
    print("=" * 60)
    
    try:
        while True:
            print("\nChoose an option:")
            print("1. Create a sample file for testing")
            print("2. Process an existing file")
            print("3. Display file content")
            print("4. Exit")
            
            choice = input("\nEnter your choice (1-4): ").strip()
            
            if choice == '1':
                create_sample_file()
            
            elif choice == '2':
                print("\n📁 File Processing Mode")
                
                # Get input filename with validation
                input_file = get_valid_filename("Enter the input filename: ", check_exists=True)
                if not input_file:
                    continue
                
                # Get output filename
                default_output = f"modified_{input_file}"
                output_file = input(f"Enter output filename (press Enter for '{default_output}'): ").strip()
                if not output_file:
                    output_file = default_output
                
                # Check if output file exists
                if os.path.exists(output_file):
                    overwrite = input(f"⚠️  '{output_file}' exists. Overwrite? (y/n): ").lower()
                    if overwrite != 'y':
                        print("Operation cancelled.")
                        continue
                
                # Process the file
                if read_and_modify_file(input_file, output_file):
                    view_result = input("Would you like to view the result? (y/n): ").lower()
                    if view_result == 'y':
                        display_file_content(output_file)
            
            elif choice == '3':
                print("\n👁️  File Display Mode")
                filename = get_valid_filename("Enter filename to display: ", check_exists=True)
                if filename:
                    display_file_content(filename)
            
            elif choice == '4':
                print("👋 Thank you for using the File Processing Lab!")
                break
            
            else:
                print("❌ Invalid choice. Please enter 1, 2, 3, or 4.")
    
    except KeyboardInterrupt:
        print("\n\n🚫 Program interrupted by user. Goodbye!")
    
    except Exception as e:
        print(f"\n❌ Unexpected error in main program: {e}")
        print("Please report this issue if it persists.")

if __name__ == "__main__":
    main()
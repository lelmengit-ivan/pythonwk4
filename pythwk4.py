def file_processor():
    """
    Reads a file, modifies its content, and writes to a new file with error handling.
    """
    print("📁 File Processor Program 📁")
    print("=" * 40)
    
    # Get input filename from user with error handling
    while True:
        try:
            input_filename = input("Enter the filename to read: ").strip()
            
            if not input_filename:
                print("❌ Please enter a filename.")
                continue
                
            # Read the original file
            with open(input_filename, 'r', encoding='utf-8') as input_file:
                content = input_file.read()
            
            break  # Exit loop if file read successfully
            
        except FileNotFoundError:
            print(f"❌ Error: File '{input_filename}' not found. Please try again.")
        except PermissionError:
            print(f"❌ Error: Permission denied to read '{input_filename}'. Please try another file.")
        except UnicodeDecodeError:
            print(f"❌ Error: Cannot decode file '{input_filename}'. It might be a binary file.")
        except Exception as e:
            print(f"❌ Unexpected error: {e}. Please try again.")
    
    # Display original content
    print(f"\n📄 Original content from '{input_filename}':")
    print("-" * 50)
    print(content)
    print("-" * 50)
    
    # Modify the content (example modifications)
    modified_content = modify_content(content)
    
    # Get output filename
    output_filename = get_output_filename(input_filename)
    
    # Write modified content to new file
    try:
        with open(output_filename, 'w', encoding='utf-8') as output_file:
            output_file.write(modified_content)
        
        print(f"\n✅ Success! Modified content written to '{output_filename}'")
        print(f"\n📝 Preview of modified content:")
        print("-" * 50)
        print(modified_content[:200] + "..." if len(modified_content) > 200 else modified_content)
        print("-" * 50)
        
    except PermissionError:
        print(f"❌ Error: Permission denied to write to '{output_filename}'.")
    except Exception as e:
        print(f"❌ Error writing to file: {e}")

def modify_content(content):
    """
    Modify the file content according to specific rules.
    Customize this function based on your needs.
    """
    # Example modifications:
    modified = content
    
    # 1. Convert to uppercase
    modified = modified.upper()
    
    # 2. Add a header
    header = "MODIFIED FILE CONTENT\n" + "=" * 25 + "\n\n"
    modified = header + modified
    
    # 3. Add a footer with timestamp
    from datetime import datetime
    footer = f"\n\nFile processed on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    modified += footer
    
    return modified

def get_output_filename(input_filename):
    """
    Generate a default output filename based on input filename.
    """
    import os
    
    # Extract name without extension
    name, ext = os.path.splitext(input_filename)
    output_filename = f"{name}_modified{ext}"
    
    # Ask user if they want to use default or custom name
    while True:
        choice = input(f"\nUse default output filename '{output_filename}'? (y/n): ").lower().strip()
        
        if choice in ['y', 'yes', '']:
            return output_filename
        elif choice in ['n', 'no']:
            custom_name = input("Enter custom output filename: ").strip()
            if custom_name:
                return custom_name
            else:
                print("❌ Please enter a valid filename.")
        else:
            print("❌ Please enter 'y' or 'n'.")

def main():
    """
    Main function to run the file processor.
    """
    try:
        file_processor()
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n💥 Unexpected error in main program: {e}")
    finally:
        print("\n" + "=" * 40)
        print("🎉 File processing completed!")

# Run the program
if __name__ == "__main__":
    main()
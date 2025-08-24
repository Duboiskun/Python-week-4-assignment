def main():
    try:
        filename=input("Enter the filename: ").strip()

        with open(filename, "r") as infile:
            content=infile.read()

        modifiedContent=content.upper()

        newFile="modified_"+filename

        with open(newFile, "w") as outfile:
            outfile.write(modifiedContent)

        print(f"Modified content written to '{newFile}'")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You do not have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occured: {e}")

if __name__ == "__main__":
    main()
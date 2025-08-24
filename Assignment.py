def file_read_write(input_file, output_file):
    try:
        with open(input_file, 'r') as infile:
            data = infile.read()
        
        processed_data = data.upper()  # Example processing: convert to uppercase
        
        with open(output_file, 'w') as outfile:
            outfile.write(processed_data)
        
        print(f"Data processed and written to {output_file}")

    except FileNotFoundError:
        print(f"Error: The file {input_file} was not found.")

    except IOError as e:
        print(f"IO Error: {e}") 

def error_handling_lab():
    input_file = 'input.txt'
    
    try:
        with open(input_file, 'r') as infile:
            data = infile.read()
            print("File read successfully.")
    except FileNotFoundError:
        print(f"Error: The file {input_file} was not found.")

    except IOError as e:
        print(f"IO Error: {e}")     

if __name__ == "__main__":
    file_read_write('input.txt', 'output.txt')
    error_handling_lab()
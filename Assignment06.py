# ------------------------------------------------------------------------------------- #
# Title: Assignment06
# Desc: This assignment demonstrates using functions and classes with consideration
#   for separation of concerns organization of programming
# Change Log: (Who, When, What)
#   PSheehy, 2026-02-27, Created Script
#   PSheehy, 2026-03-01, Created Classes and function stubs with descriptive
#                           document strings.
# ------------------------------------------------------------------------------------- #
import json

#-- Data --#
# Define the global variables and constants
MENU: str = """
---- Course Registration Program -------- 
  Select from the following menu:  
    1. Register a Student for a Course
    2. Show current data  
    3. Save data to a file
    4. Exit the program
----------------------------------------- 

"""
FILE_NAME: str = "Enrollments.json"

menu_choice: str = ""  # Hold the choice made by the user.
students: list = []  # a table of student data

""" Font modifications for my own reference
RED "\033[31m"            # sets color to red
GREEN "\033[32m"
BLUE "\033[34m"
MAGENTA "\033[35m"
FRAMED "\033[51m"        # Adds a box around all connected text of the same color
UNDERLINED "\033[4m"     # Underlines all connected text.
RESET "\033[0m"          # Resets the color to default
"""

# Start Class and Function definitions

# -- Processing --#
class FileProcessor:
    """
    A collection of file processing functions for dealing with JSON files
    and processing data

    ChangeLog: (Who, When, What)
        PSheehy, 2026-03-01, Created Class
    """


    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        """
        A function to read data from a JSON file into a list of student data
        dictionaries.
        Data is assumed to use keys: FirstName, LastName, CourseName

        ChangeLog: (Who, When, What)
            PSheehy, 2026-03-01, Created Function

        :param file_name: Name of the file being read
        :param student_data: List of Dicts to store read data in
        :return: student_data list of dicts
        """
        file = None # Set the local file veriable

        try:
            file = open(file_name, "r")
            student_data = json.load(file)
            print("Data loaded from file")


        except FileNotFoundError as e:
            # Set up the custom message in the function, and change the filename
            #   color to green for emphasis
            IO.output_error_messages(message=\
                              f"The file \033[32m{file_name}\033[0m not found!", error=e)
        except Exception as e:
            IO.output_error_message(message="There was a non-specific error!", error=e)
        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()
        return student_data


    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """
        A function to write the list of dict student data to a JSON file

        ChangeLog: (Who, When, What)
            PSheehy, 2026-03-01, Created Function

        :param file_name: Name of the file being created or overwritten
        :param student_data: list of student data to be stored in the file
        :return: None
        """
        file = None

        try:
            file = open(file_name, "w")
            json.dump(student_data, file, indent=2)
            print("Data written to file")

        except TypeError as e:
            IO.output_error_messages(message=\
                           "Please check that the data is a valid JSON format!", error=e)
        except Exception as e:
            IO.output_error_message(message="There was a non-specific error!", error=e)
        finally:
            # Check if a file object exists and is still open
            if file is not None and file.closed == False:
                file.close()


    @staticmethod
    def invalid_name(input_string: str):
        """
        A function that checks each character in the input string is valid for a name
        i.e., alphabet characters and ",", "-" are allowed. All others are not

        ChangeLog: (Who, When, What)
            PSheehy, 2026-03-01, Created Function

        :param input_string: String of text to check for numbers
        :return: True if none valide char found in string, false if not found.
        """
        if not input_string.isalpha():  # If there are non-alphebet chars
            for char in input_string:   # loop through the whole string
                if char.isdigit() or (not char.isalpha() and char not in (",","-")):
                    # check if any charracters are digits or forbidden symbols
                    return True         # If yes, return now.

        return False


    @staticmethod
    def set_print_width(student_data: list, default_width: int = 20):
        """
        A function that checks through the loaded student data to capture the maximum
        character width of a name or course in the list, and return this length+1.
        Assume data uses keys: FirstName, LastName, CourseName

        ChangeLog: (Who, When, What)
            PSheehy, 2026-03-01, Created Function

        :param student_data: the list to check
        :param default_width: Assumed default width of 20 chars, or custem
        :return: An integer of the longest string length in the list
        """
        student_max_width: int = 0
        max_width: int = default_width

        for student in student_data:
            student_max_width = max(len(student["FirstName"]), \
                                    len(student["LastName"]), \
                                    len(student["CourseName"]))
            if student_max_width > max_width:
                max_width = student_max_width+1

        return  max_width

#-- Presentation (Input/Output --#
class IO:
    """
    A collection of presentation functions for gathering and displaying student data

    ChangeLog: (Who, When, What)
        PSheehy, 2026-03-01, Created Class
    """

    @staticmethod
    def output_error_messages(message: str, error: Exception = None):
        """
        A Function that displays a custom error message as well as the option for a
            technical error message

        ChangeLog: (Who, When, What)
            PSheehy, 2026-03-01, Created Function

        :param message: Custom error message to be displayed
        :param error: Optional technical error message
        :return: None
        """
        print()
        print(message)
        if error is not None:
            print(f"\033[31m -- Technical error Message --\033[0m")
            print(error, error.__doc__, type(error), sep="\n")


    @staticmethod
    def output_menu(menu: str):
        """
        A function to display the menu string to the user

        ChangeLog: (Who, When, What)
            PSheehy, 2026-03-01, Created Function

        :param menu: Custom menu string
        :return: None
        """
        print()     # Clear space around the menu
        print(menu)
        print()


    @staticmethod
    def input_menu_choice():
        """
        A function to gather user input for a menu choice and return the input.

        ChangeLog: (Who, When, What)
            PSheehy, 2026-03-01, Created Function

        :return: a string of 1, 2, 3, or 4
        """
        choice: str = ""
        try:
            choice = input("What would you like to do? ")
            if choice not in ("1", "2", "3", "4"):
                raise Exception("Please, choose only 1, 2, 3, or 4")

        except Exception as e:
            IO.output_error_messages(message=e.__str__(), error=None)

        return choice


    @staticmethod
    def output_student_courses(student_data: list):
        """
        A function to display the list of student data given.
        Data uses keys: FirstName, LastName, CourseName

        ChangeLog: (Who, When, What)
            PSheehy, 2026-03-01, Created Function

        :param student_data:  The list of data to be displayed
        :return: None
        """
        print_width: int = FileProcessor.set_print_width(student_data=student_data)
        print()
        print("Current registerd students are: ")
        print("=" * 60)
        try:
            if student_data == []:
                raise Exception("No students registered due to missing file")
                # raise an error as there are no students registered

            print("{:<{width}}{:<{width}}{:<{width}}"\
                  .format("Student First Name,", "Student Last Name,", "Course Name",\
                          width=print_width))

            for student in student_data:
                print(f"{student["FirstName"]+",":<{print_width}}"\
                      f"{student["LastName"]+",":<{print_width}}"\
                      f"{student["CourseName"]:<{print_width}}")

            # I'm trying to adjust for longer names, so the list looks neat
            """ for student in student_data:
                print(f'{student["FirstName"]}, '
                      f'{student["LastName"]}, {student["CourseName"]}')"""

        except Exception as e:
            IO.output_error_messages(message=e.__str__(), error=None)
        print("=" * 60)


    @staticmethod
    def input_student_data(student_data: list):
        """
        A function to gather additional student data and add to the current list
        Data uses keys: FirstName, LastName, CourseName

        ChangeLog: (Who, When, What)
            PSheehy, 2026-03-01, Created Function

        :param student_data: List of current student data
        :return: current student data with new input appended
        """
        student_first_name: str = ""
        student_last_name: str = ""
        course_name: str = ""
        student: dict = {}

        try:
            student_first_name = input("Enter the student's first name: ")
            if FileProcessor.invalid_name(student_first_name):
                # This is my custom error check for numbers in the name
                raise ValueError("Please only input alphebet characters or , - symbols")

            student_last_name = input("Enter the student's last name: ")
            if FileProcessor.invalid_name(student_last_name):
                # This is my custom error check for numbers in the name
                raise ValueError("Please only input alphebet characters or , - symbols")

            course_name = input("Please enter the name of the course: ")

            student = {"FirstName": student_first_name,
                       "LastName": student_last_name,
                       "CourseName": course_name}
            student_data.append(student)

        except ValueError as e:
            IO.output_error_messages(message=e.__str__(), error=None)
        except Exception as e:
            IO.output_error_messages(message="There was a non-specific error!", error=e)

        return student_data


# End of Class and Function definitions

# Beginning of the main body of this script
# When the program starts, read the file data into a list of lists (table)
# Extract the data from the file
students = FileProcessor.read_data_from_file(file_name=FILE_NAME,student_data=students)

while True:

    # Present the menu of choices
    IO.output_menu(menu=MENU)
    menu_choice = IO.input_menu_choice()

    # Input user data
    if menu_choice == "1":
        IO.input_student_data(student_data=students)
        IO.output_student_courses(student_data=students) # output the updated list

        continue

    # Present the current data
    elif menu_choice == "2":

        # Process the data to create and display a custom message
        IO.output_student_courses(student_data=students)
        continue

    # Save the data to a file
    elif menu_choice == "3":

        # Write the data to the file
        FileProcessor.write_data_to_file(file_name=FILE_NAME,student_data=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop

print("Program Ended")

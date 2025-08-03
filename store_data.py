
# PROGRAM NAME: track_it
# FUNCTION NAME: store_data
# PARAMETERS: the function receives only the data class 
# PURPOSE: Save the output of performed track_it

###################################
# IMPORTED MODULES
###################################

import datetime
from colorama import Fore, Style, Back, init

###################################
# IMPORTED FUNCTIONS
###################################


###################################
# CORE FUNCTION
###################################


def store_data(data):
    """
    The function store data in a files if the user want to keep ip... file name is automatically generate
    """

    init(autoreset=True)  # init colorama 

    # create the file with the name is "data.target_ip_today_date.txt
    cur_date = datetime.date.today()
    cur_date = str(cur_date)
    name = data.target_ip.replace(".", "_")
    filename = cur_date + "_" + name + ".txt"
        
    # create the file
    try:    
        with open(filename, "x") as f: pass
    except OSError as error:
        if isinstance(error, FileExistsError):
            with open(filename, "a") as f:
                f.write("\n-----------------\n")
        else:
            print(f"{Fore.YELLOW} An error occurred: {Fore.RED}{error}{Style.RESET_ALL}") # inform user about error
            return None
        
    # file the file
    for x, content in data.answer_dict.items():            # iterate the data.answer_dict in a for loop

        try:
            with open(filename, "a") as f: 
                f.write(f"{content}\n")                # append the value for data.answer_dict[x]

        except OSError as error:
            print(f"An error occurred : {error}") # add a standard line to describe the error
            continue
        
    # no explicity close the file needed
    
    # no return neeeded





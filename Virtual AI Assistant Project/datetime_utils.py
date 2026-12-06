## import the libraries for date and time
from datetime import datetime
## Get the current date and time
def get_current_date():
    current_date = datetime.now()
    formatted_date = current_date.strftime("%d-%m-%Y")
    return formatted_date

def get_current_time():
    current_time = datetime.now()
    formatted_time = current_time.strftime("%I:%M:%S %p")
    return formatted_time

## display the current date and time
def display_date_time(name):
    current_date = get_current_date()
    current_time = get_current_time()
    print(f"\nAssistant: {name} Current Date: {current_date}")
    print(f"Assistant: {name} Current Time: {current_time}")

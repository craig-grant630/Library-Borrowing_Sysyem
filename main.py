import display_interfaces as display
import handle_files as files

#=======================================================================================================================
# Starting and running the program
def start():
    files.FileHandler()
    display.Interfaces()
    files.UpdateFiles()

start()
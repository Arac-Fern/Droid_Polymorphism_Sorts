"""Program code"""

# David Barnes
# CIS 226
# 05-28-26

# Aracely F
# CIS 226
# Oct. 26, 2026

# First party imports
from droids import DroidCollection
from userinterface import UserInterface


def main(*args):
    """Method to run program"""

    # Create a new instance of droid collection
    droid_collection = DroidCollection()

    # Dummy data for droid collection
    droid_collection.create_dunder_methods()

    # Create a new instance of the user interface
    user_interface = UserInterface(droid_collection)

    # Display greeting to user
    user_interface.display_greeting()

    # Display main menu and get choice from user
    choice = user_interface.get_menu_choice(5, user_interface.display_main_menu)

    # While the choice is not 3 (exit)
    while choice < 5:
        # If 1, create droid
        if choice == 1:
            user_interface.create_droid()
        # Else if 2, print list
        elif choice == 2:
            user_interface.print_droid_list()
        elif choice == 3:
            user_interface.sort_by_model()
        elif choice == 4:  # FIXME!!!
            user_interface.sort_by_price()
        # Re-prompt for input
        choice = user_interface.get_menu_choice(5, user_interface.display_main_menu)

    # Display exiting program message.
    user_interface.display_exit_message()

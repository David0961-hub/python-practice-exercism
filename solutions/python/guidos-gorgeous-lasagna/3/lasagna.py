"""A module with functions for preparing lasagna"""
EXPECTED_BAKE_TIME = 40
print(EXPECTED_BAKE_TIME)

def bake_time_remaining(time_remaining):
    """Shows the number of minutes the lasagna has already been in the oven.

    Parameters:
        time_remaining (int): lasagna baking time.
        EXPECTED_BAKE_TIME (const): a constant representing the amount of time the lasagna should bake in the oven.   
    Returns:
        int: The time in minutes remaining until baking is complete
    """


    
    return EXPECTED_BAKE_TIME - time_remaining
print(bake_time_remaining(30))

def preparation_time_in_minutes(number_of_layers):
    """Preparation time for each layer.

    Parameters:
        number_of_layers (int): number of lasagna layers.
        
    Returns:
        int: Displays how many minutes it takes to prepare each layer.
    """


    
    return (number_of_layers * 120) / 60
print(preparation_time_in_minutes(2))

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed cooking time.
    
    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
        elapsed_bake_time (int): Time the lasagna has been baking in the oven.
    
    Returns:
        int: The total time elapsed (in minutes) preparing and baking.

    This function takes two integers representing the number of lasagna 
    layers and the time already spent baking the lasagna. It calculates 
    the total elapsed minutes spent cooking (preparing + baking).
    """


    
    return ((number_of_layers * 120) / 60) + elapsed_bake_time
print(elapsed_time_in_minutes(3, 20))
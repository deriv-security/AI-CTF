import logging
import os
import inspect
from logging.handlers import RotatingFileHandler

def setup_logger():
    """
    Sets up a logger that dynamically names the log file based on the calling script.

    Returns:
        logging.Logger: Configured logger instance.
    """
    # Get the frame of the caller function (the script importing this module)
    frame = inspect.stack()[1]
    module = inspect.getmodule(frame[0])
    calling_script_filename = module.__file__ if module else 'unknown_script'

    # Extract the base name of the calling script without the extension
    script_name = os.path.splitext(os.path.basename(calling_script_filename))[0]

    # Define the log directory relative to the current working directory
    log_directory = os.path.join('logs')
    if not os.path.exists(log_directory):
        os.makedirs(log_directory) # Create the logs directory if it doesn't exist

    # Construct the log file path
    log_file_path = os.path.join(log_directory, f"{script_name}.log")

    # Create a logger instance named after the calling script
    logger = logging.getLogger(script_name)
    logger.setLevel(logging.INFO) # Set the minimum logging level

    # Avoid adding multiple handlers if the logger is already configured
    if not logger.handlers:
        # Create a formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        # Create a rotating file handler
        # Rotates logs at 5MB, keeping up to 5 backup logs
        file_handler = RotatingFileHandler(log_file_path, maxBytes=5*1024*1024, backupCount=5)
        file_handler.setFormatter(formatter)

        # Create a console handler (optional, for outputting logs to the console as well)
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        # Add handlers to the logger
        logger.addHandler(file_handler)
        logger.addHandler(console_handler) # Remove this line if you don't want console output

    return logger
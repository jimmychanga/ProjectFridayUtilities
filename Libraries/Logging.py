import logging

def create_logger(name: str, log_file: str, level: str = "INFO"):
    """
    Creates and returns a logger with the specified name, log file, and level.

    Args:
        name (str): Name of the logger.
        log_file (str): Path to the log file.
        level (str): Logging l
        evel (e.g., "INFO", "DEBUG").

    Returns:
        logging.Logger: Configured logger instance.
    """

    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    # Prevent duplicate handlers if method is called multiple times
    if not logger.handlers:
        file_handler = logging.FileHandler(log_file)
        formatter = logging.Formatter('%(asctime)s %(levelname)s %(name)s: %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger

def write_log(message: str, level: str = "info"):
    logger = create_logger("friday_api", "/var/log/friday_api.log", "INFO")
    if level == "info":
        logger.info(message)
    elif level == "warning":
        logger.warning(message)
    elif level == "error":
        logger.error(message)
    elif level == "debug":
        logger.debug(message)
    else:
        logger.info(message)

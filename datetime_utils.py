import time

def get_current_date():
    date = time.localtime(time.time())
    # Return the date
    return f"{date.tm_mday}/{date.tm_mon}/{date.tm_year} ({date.tm_zone})"

def get_current_time():
    date = time.localtime(time.time())
    # Return the time
    return f"{date.tm_hour}:{date.tm_min}:{date.tm_sec} ({date.tm_zone})"

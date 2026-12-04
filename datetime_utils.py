import time

def get_current_date(): 
    date = time.ctime(time.time()).split(' ')
    return f"{date[3]} {date[1]} {date[-1]}"

def get_current_time():
    return time.ctime(time.time()).split(' ')[4]

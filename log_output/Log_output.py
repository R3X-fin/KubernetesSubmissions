import time
from datetime import datetime
import string
import random
def id_generator(size, chars=string.ascii_uppercase + string.digits):
    return ''.join(random.choice(chars) for _ in range(size))

xd = id_generator(25)
while True:
    current_dateTime = datetime.now()
    print(current_dateTime,xd)
    time.sleep(5)
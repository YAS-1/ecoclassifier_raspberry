from motors import initialize_servo, open_flap, close_flap, cleanup
import time

initialize_servo()
time.sleep(2)

open_flap()
time.sleep(2)

close_flap()

cleanup()
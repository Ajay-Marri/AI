import threading  # lets you created and manage therads (runs multiple task at once)
import time

lock = threading.Lock()

# lock: when you use multithreading many threads can try to access and modify the same
# data at the same time, this can cause confusion or wrong results - this problem is called race condition


def print_nums():
    for i in range(6):
        with lock:
            print('number', i)
        time.sleep(1)  # used here for sleep


def print_let():
    for i in ['A', 'B', 'C', 'D', 'E', 'F']:
        with lock:
            print('letter', i)
        time.sleep(1)


t1 = threading.Thread(target=print_nums)
t2 = threading.Thread(target=print_let)

#targer: when you created a thread in python, you must tells it what wotk it should do
# that work is a function and you pass that function name to the thread using the target argument

t1.start()  # when we use this thread start running
t2.start()

t1.join()  # makes the main program wait until thread are finished
t2.join()

lock.acquire()  # thread takes the lock
lock.release()  # thread release the lock


# -------------------------------------------------------------------------------------------------------------------------------------------------

# Banking System

balance=1000
lock=threading.Lock()

def deposit(amount):
    global balance
    for _ in range(5):
        time.sleep(1)
        lock.acquire()
        balance+=amount
        print(f"deposited {amount} is now {balance}")
        lock.release()
def withdraw(amount):
    global  balance
    for _ in range(5):
        time.sleep(1)
        lock.acquire()
        balance-=amount
        print(f'withdrawn {amount} now balance {balance}')
        lock.release()

t1=threading.Thread(target=deposit,args=(1000,))
t2=threading.Thread(target=withdraw,args=(500,))

t1.start()
t2.start()

t1.join()
t2.join()


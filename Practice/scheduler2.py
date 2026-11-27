import time
import datetime
import schedule 

def fun():
    print("inside fun at :",datetime.datetime.now())

def main():
    print("inside marvellous automationscript at:",datetime.datetime.now())

    schedule.every(20).seconds.do(fun)

#problem

if __name__ == "__main__":
    main()

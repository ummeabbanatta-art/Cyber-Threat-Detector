import time

# This function creates a controlled high-CPU test process.
def run_cpu_test():

    print("CPU stress test started...")

    end_time = time.time() + 20

    while time.time() < end_time:
        result = 0
        for number in range(10000):
            result += number * number

    print("CPU stress test completed safely.")


if __name__ == "__main__":
    run_cpu_test()
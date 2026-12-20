import platform
import datetime

def kernel_guard():
    print("================================")
    print("       KERNEL GUARD SYSTEM")
    print("================================")

    print("System:", platform.system())
    print("Processor:", platform.processor())
    print("Python Version:", platform.python_version())
    print("Date:", datetime.datetime.now())

    print("\nKernelGuard is running...")
    print("System monitoring initialized.")
    print("Status: ACTIVE")

if __name__ == "__main__":
    kernel_guard()

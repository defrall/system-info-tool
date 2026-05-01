import platform

def get_system_info():
    print("=== System Information ===\n")
    
    print(f"OS: {platform.system()} {platform.release()}")
    print(f"Processor: {platform.processor()}")

if __name__ == "__main__":
    get_system_info()

import sys

def greet(name="World"):
    return f"Hello, {name} from Docker!"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(greet(sys.argv[1]))
    else:
        print(greet())

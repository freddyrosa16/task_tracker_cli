import sys
from add import add

def main():
    file_path = 'tasks.json'
    args = sys.argv[1:]
    if len(sys.argv) < 2:
        print('Missing arguments.')
        sys.exit(1)
    
    if args[0] == 'add':
        add()



if __name__ == '__main__':
    main()

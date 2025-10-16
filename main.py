import os

def ccwc(flag, file):
    if flag == '-c':
        print(f'{os.path.getsize(file)}  {file}')
    elif flag == '-l' or flag == '-w' or flag == '-m' or '.' in flag:
        with open(file, "rb") as f:
            raw = f.read()
        text = raw.decode("utf-8", errors="surrogatepass") # read() reads the whole file in as a one big string
        line_count = len(text.splitlines()) # splitlines() splits the string using the \n as the separator so all lines will be in an array
        word_count = len(text.strip().split()) # strip that big string of any \n chars and spaces to get words in the file 
        char_count = len(text) # gets the length of the big string which will include all the chars including \n and spaces

        if flag == '-l':
            print(f'{line_count}  {file}')
        elif flag == '-w':
            print(f'{word_count}  {file}')
        elif flag == '-m':
            print(f'{char_count}  {file}')
        else:
            print(f'{line_count} {word_count} {char_count}  {file}')


try:
    while True:
        input_arr = input().split(" ")
        if input_arr[0] != "ccwc" and input_arr[0] == "cat":
            ccwc(input_arr[-1], input_arr[1])
        elif input_arr[0] != "ccwc" and input_arr[0] != "cat":
            print("Sorry for the tool to work it must start with 'ccwc'")
        else:
            try:
                ccwc(input_arr[1], input_arr[2])
            except IndexError:
                ccwc(input_arr[1], input_arr[1])
            
except KeyboardInterrupt:
    print("\nThe programme was closed due to Ctrl+C")

    


    


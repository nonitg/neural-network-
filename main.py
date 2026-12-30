import kagglehub

def load_dataset():
    path = kagglehub.dataset_download("hojjatk/mnist-dataset", output_dir="dataset")
    print(path)

def convert_hex(hex):
    lst = [1, 16, 256, 4096, 65536, 1048576, 16777216, 268435456]
    num = 0

    i = len(hex) - 1
    while i >= 0:
        a = abs(i - (len(hex)-1))
        placeholder = 0

        if type(hex[a]) == str:
            if hex[a] == 'a':
                placeholder = 10
            elif hex[a] == 'b':
                placeholder = 11
            elif hex[a] == 'c':
                placeholder = 12
            elif hex[a] == 'd':
                placeholder = 13
            elif hex[a] == 'e':
                placeholder = 14
            elif hex[a] == 'f':
                placeholder = 15
            else:
                placeholder = int(hex[a])

        print(num, lst[i], placeholder)
        num = num + lst[i] * placeholder
        i -= 1

    return num



if __name__ == "__main__":
    print(convert_hex('3f8'))

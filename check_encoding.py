import chardet

def detect_encoding(file_path):
    with open(file_path, 'rb') as f:
        raw_data = f.read()
        result = chardet.detect(raw_data)
        return result['encoding']

if __name__ == "__main__":
    encoding = detect_encoding('requirements.txt')
    print(f"requirements.txt 文件编码: {encoding}")
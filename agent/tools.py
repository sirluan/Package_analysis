class Tools:
    '''
    工具类
    read_file: 读取文件内容
    write_file: 写入内容到文件
    '''

    @staticmethod
    def read_file(file_path):
        file_path = file_path.strip()
        file_path = file_path.strip('\n')
        with open(file_path, 'r') as file:
            return file.read()
        
    @staticmethod
    def write_file(file_path, content):
        with open(file_path, 'w') as file:
            file.write(content)
            
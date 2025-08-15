from __future__ import annotations
import os

class BaseFile:
    def __init__(self, path: str):
        self.path = path
        self.basename = os.path.basename(path)
        self.extension = os.path.splitext(path)[1] if os.path.isfile(path) else ''
        self.size = os.path.getsize(path) if os.path.isfile(path) else 0
    def __str__(self):
        return f"File: {self.path} \nBasename: {self.basename} \nExtension: {self.extension} \nSize: {self.size} bytes"

    __repr__ = __str__

class BaseFileTree:
    def __init__(self, path: str):
        self.path = path
        self.basename = os.path.basename(path)
        self.childfiles = [BaseFile(os.path.join(path, f)) for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
        self.childfolders = [BaseFileTree(os.path.join(path, f)) for f in os.listdir(path) if os.path.isdir(os.path.join(path, f))]

    def __str__(self):
        return f"Folder: {self.path} \nFiles: {len(self.childfiles)} \nFolders: {len(self.childfolders)}"
    
    __repr__ = __str__

    def __dfs(self, file: BaseFile|BaseFileTree, level: int = 0):
        if os.path.isdir(file.path):
            print("|\t"*level + f"|- {file.basename}/")
            for child in file.childfolders:
                self.__dfs(child, level + 1)
            for child in file.childfiles:
                print("|\t"*(level + 1) + f"|- {child.basename}")
    
    @property
    def details(self):
        print(f"Folder: {self.path}")
        print("Files:")
        self.__dfs(self,0)
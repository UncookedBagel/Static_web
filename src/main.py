from textnode import *
from htmlnode import *
from functions import *
import sys


def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    
    copy_all()
    print(basepath)
    generate_pages_recursively("content","template.html","docs",basepath)
main()
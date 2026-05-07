from textnode import *
from htmlnode import *
from functions import *
import sys


def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[0]
    else:
        basepath = "/"
    
    copy_all()
    generate_pages_recursively("content","template.html","docs",basepath)
main()
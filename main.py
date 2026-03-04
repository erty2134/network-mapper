import sys
import tkinter as tk

root = tk.Tk();

def main(argc:int, argv:list[str]):
    root.columnconfigure(0, weight=1);
    root.columnconfigure(1, weight=3);
    root.columnconfigure(2, weight=1);
    root.rowconfigure(0,weight=1);
    root.rowconfigure(1,weight=4);
    root.rowconfigure(2,weight=1);

    tk.Frame(root, bg="white", bd=3,relief="solid").grid(row=0, column=0, sticky="nsew");
    tk.Frame(root, bg="white", bd=3,relief="solid").grid(row=1, column=0, sticky="nsew");
    tk.Frame(root, bg="white", bd=3,relief="solid").grid(row=2, column=0, sticky="nsew");

    tk.Frame(root, bg="white", bd=3,relief="solid").grid(row=0, column=1, sticky="nsew");
    tk.Frame(root, bg="white", bd=3,relief="solid").grid(row=1, column=1, sticky="nsew");
    tk.Frame(root, bg="white", bd=3,relief="solid").grid(row=2, column=1, sticky="nsew");

    tk.Frame(root, bg="white", bd=3,relief="solid").grid(row=0, column=2, sticky="nsew");
    tk.Frame(root, bg="white", bd=3,relief="solid").grid(row=1, column=2, sticky="nsew");
    tk.Frame(root, bg="white", bd=3,relief="solid").grid(row=2, column=2, sticky="nsew");



    

    root.mainloop();


if (__name__=="__main__"):main( len(sys.argv), sys.argv);

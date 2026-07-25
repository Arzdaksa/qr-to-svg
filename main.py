import qrcode
import qrcode.image.svg
import cv2
from qreader import QReader
import tkinter as tk
from tkinter import ttk
import os

from torch.autograd import variable


def get_link(path):
    reader = QReader()

    image = cv2.imread(path)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    decoded = reader.detect_and_decode(image=image)
    print(decoded)

    return decoded


def create_qr_svg(url: str, output_path: str, box_size: int = 500, border: int = 4):
    factory = qrcode.image.svg.SvgPathImage

    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M,  # H=30%, Q=25%, M=15%, L=7%
        box_size=box_size,
        border=border,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(image_factory=factory)
    img.save(output_path)
    print(f"Saved: {output_path}")


class App:
    svg_path_entry = None
    qr_path_entry = None
    generate_btn = None
    err_label = None
    qr_path_label = None

    check_box = None
    check_box_val = None
    radio_val = None
    pic_radio = None
    link_radio = None

    def __init__(self):
        self.root = tk.Tk()
        self.root.geometry("400x400")
        self.root.title("QR -> SVG")
        self.root.resizable(width=False, height=False)

        style = ttk.Style()
        style.theme_use('clam')

        self.radio_val = tk.IntVar(value=1)

        self.build_app()
        self.root.mainloop()


    def build_app(self):
        welcome_label = tk.Label(self.root, text="Welcome to arzs QR to SVG converter", font=('Arial', 16))
        welcome_label.pack()

        self.make_room()
        self.make_room()


        self.pic_radio = tk.Radiobutton(self.root, text="PIC", variable=self.radio_val, value=1, command=self.show_selection)
        self.pic_radio.pack()

        self.link_radio = tk.Radiobutton(self.root, text="LINK", variable=self.radio_val, value=0, command=self.show_selection)
        self.link_radio.pack()

        self.qr_path_label = tk.Label(self.root, text="Photo name: ", font=('Arial', 12))
        self.qr_path_label.pack()

        self.qr_path_entry = tk.Entry(self.root)
        self.qr_path_entry.pack()

        self.make_room()

        svg_path_label = tk.Label(self.root, text="SVG name: ", font=('Arial', 12))
        svg_path_label.pack()

        self.svg_path_entry = tk.Entry(self.root)
        self.svg_path_entry.pack()

        self.make_room()

        self.generate_btn = tk.Button(self.root, text="Generate", command=lambda :self.generate(), font=('Arial', 12))
        self.generate_btn.pack()

        self.check_box_val = tk.IntVar()
        self.check_box = tk.Checkbutton(self.root, text="Open destination folder", variable=self.check_box_val, font=('Arial', 12))
        self.check_box.pack()

        self.err_label = tk.Label(self.root, text="", font=('Arial', 16))
        self.err_label.pack()

    def show_selection(self):
        if self.radio_val.get() == 0:
            self.qr_path_label.config(text="Enter link: ")
        elif self.radio_val.get() == 1:
            self.qr_path_label.config(text="Photo name: ")


    def generate(self):
        self.err_label.config(text="")
        output_path = self.svg_path_entry.get()
        input_path = self.qr_path_entry.get()

        choice = self.radio_val.get()

        if not input_path or not output_path:
            self.err_label.config(text="Please enter values")
            return

        output_path = f'qr_as_svg/{output_path}.svg'
        input_path = f'qr_folder/{input_path}.jpg'

        if not os.path.exists(input_path) and choice == 1:
            self.err_label.config(text="Photo does not exist")
            return

        if choice == 1:
            link = get_link(input_path)
        else:
            link = input_path #input can be link if chosen

        create_qr_svg(link, output_path, border=4)
        self.err_label.config(text="SVG generated!")

        if self.check_box_val.get():
            os.startfile('qr_as_svg')


    def make_room(self):
        tk.Label(self.root, text="").pack()


app = App()


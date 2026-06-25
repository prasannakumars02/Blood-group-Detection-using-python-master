# from tkinter import *
# from tkinter import messagebox, filedialog
# from PIL import Image, ImageTk
# import cv2
# import numpy as np
# from matplotlib import pyplot as plt

# blood = [False, False, False, False]
# q = 1
# f = 0
# v = 0
# p1 = ''
# p2 = ''
# p3 = ''
# p4 = ''


# class Login(Frame):
#     def __init__(self, master=None):
#         Frame.__init__(self, master)
#         self.master = master
#         self.init_window()

#     def init_window(self):
#         self.configure(background='powder blue')
#         self.pack(fill=BOTH, expand=1)
#         self.master.iconbitmap(r"C:\Users\Prasannakumar\Downloads\Blood-group-Detection-using-python-master (1)\Blood-group-Detection-using-python-master\Blood.ico")


#         # ✅ FIXED ICON PATH
#         # self.master.iconbitmap(r'D:\Blood-group-Detection-using-python\Blood.ico')

#         menu = Menu(self.master)
#         self.master.config(menu=menu)

#         file = Menu(menu)
#         stage = Menu(menu)
#         file.add_cascade(label="Process", menu=stage)
#         file.add_command(label="Restart", command=self.restart)
#         file.add_command(label="Exit", command=self.quit)
#         menu.add_cascade(label="File", menu=file)

#         stage.add_command(label="Process 1: Green Plane Extraction", command=self.gp)
#         stage.add_command(label="Process 2: Auto Threshold", command=self.autothresh)
#         stage.add_command(label="Process 3: Adaptive Threshold:Ni Black", command=self.Adapthresh)
#         stage.add_command(label="Process 4: Morphology: Fill Holes", command=self.Fill_holes)
#         stage.add_command(label="Process 5: Advanced Morphology: Remove small objects", command=self.Remove_small_objects)
#         stage.add_command(label="Process 6: Histogram", command=self.Histogram)
#         stage.add_command(label="Process 7: Quantification", command=self.HSV_Luminance)

#         # Labels
#         Label(self, text="Reagent Anti-A", font=("Helvetica", 12)).place(x=160, y=475)
#         Label(self, text="Reagent Anti-B", font=("Helvetica", 12)).place(x=480, y=475)
#         Label(self, text="Reagent Anti-D", font=("Helvetica", 12)).place(x=780, y=475)
#         Label(self, text="Control Reagent", font=("Helvetica", 12)).place(x=1070, y=475)

#         # Buttons
#         Button(self, text="Choose Image", command=self.imagesel1).place(x=170, y=500)
#         Button(self, text="Choose Image", command=self.imagesel2).place(x=490, y=500)
#         Button(self, text="Choose Image", command=self.imagesel3).place(x=790, y=500)
#         Button(self, text="Choose Image", command=self.imagesel4).place(x=1080, y=500)

#         self.ep = Button(self, text="Process", font=("Helvetica", 12), fg='red', relief=SUNKEN)
#         self.ep.place(x=650, y=575)

#     def quit(self):
#         global q
#         q = 0
#         root.destroy()

#     def restart(self):
#         global q
#         q = 1
#         root.destroy()

#     def message(self, msg):
#         messagebox.showinfo("Result", msg + " Confirmed")

#     def start1(self):
#         self.start(p1, "Anti A")
#         self.start2()

#     def imagesel1(self):
#         self.load_image("Anti A", 75, 50, 1)

#     def start2(self):
#         self.start(p2, "Anti B")
#         self.start3()

#     def imagesel2(self):
#         self.load_image("Anti B", 375, 50, 2)

#     def start3(self):
#         self.start(p3, "Anti D")
#         self.start4()

#     def imagesel3(self):
#         self.load_image("Anti D", 675, 50, 3)

#     def start4(self):
#         self.start(p4, "Control")
#         self.check()

#     def imagesel4(self):
#         self.load_image("Control", 975, 50, 4)

#     def load_image(self, label, x, y, index):
#         global v, p1, p2, p3, p4
#         v += 1
#         path = filedialog.askopenfilename()
#         filename = path.split('/')[-1] if '/' in path else path.split('\\')[-1]
#         if index == 1:
#             p1 = path
#         elif index == 2:
#             p2 = path
#         elif index == 3:
#             p3 = path
#         elif index == 4:
#             p4 = path

#         img = Image.open(path)
#         img_resized = img.resize((300, 425), Image.LANCZOS)

#         photo = ImageTk.PhotoImage(img_resized)
#         label_img = Label(self, image=photo)
#         label_img.image = photo
#         label_img.place(x=x, y=y)

#         if v == 4:
#             self.ep.configure(relief=RAISED, fg='green', command=self.start1)

#     def process1(self, p, r):
#         img = cv2.imread(p)
#         gi = img[:, :, 1]
#         cv2.imwrite("p1" + r + ".png", gi)
#         return gi

#     def process2(self, p, r):
#         gi = self.process1(p, r)
#         _, th = cv2.threshold(gi, 0, 255, cv2.THRESH_OTSU)
#         cv2.imwrite("p2" + r + ".png", th)

#     def process3(self, p, r):
#         img = cv2.imread('p2' + r + '.png', 0)
#         th4 = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 14)
#         cv2.imwrite("p3" + r + ".png", th4)

#     def process4(self, r):
#         gi = cv2.imread('p3' + r + '.png', cv2.IMREAD_GRAYSCALE)
#         _, gi_th = cv2.threshold(gi, 220, 255, cv2.THRESH_BINARY_INV)
#         gi_floodFill = gi_th.copy()
#         h, w = gi_th.shape[:2]
#         mask = np.zeros((h + 2, w + 2), np.uint8)
#         cv2.floodFill(gi_floodFill, mask, (0, 0), 255)
#         gi_out = gi_th | cv2.bitwise_not(gi_floodFill)
#         cv2.imwrite('p4' + r + '.png', gi_out)

#     def process5(self, r):
#         img = cv2.imread('p4' + r + '.png')
#         kernel = np.ones((5, 5), np.uint8)
#         opened = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
#         closed = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, kernel)
#         cv2.imwrite('p5' + r + '.png', closed)

#     def process7(self, r):
#         img = cv2.imread('p5' + r + '.png', 0)
#         img2 = cv2.imread('p1' + r + '.png', 0)
#         mask = np.ones(img.shape[:2], np.uint8)
#         hist = cv2.calcHist([img2], [0], mask, [256], [0, 256])
#         n, s, ss = 0, 0, 0
#         for y in hist:
#             s += y
#             n += 1
#         mean = s / n
#         for y in hist:
#             ss += (y - mean) ** 2
#         ss /= n
#         sd = abs(ss) ** 0.5
#         return 1 if sd < 580 else 0

#     def start(self, p, r):
#         global blood
#         self.process1(p, r)
#         self.process2(p, r)
#         self.process3(p, r)
#         self.process4(r)
#         self.process5(r)
#         result = self.process7(r)
#         if result == 1:
#             idx = ["Anti A", "Anti B", "Anti D", "Control"].index(r)
#             blood[idx] = True

#     def check(self):
#         if blood[3]:
#             self.message("Invalid")
#         elif not blood[0] and not blood[1] and blood[2]:
#             self.message("O+")
#         elif not blood[0] and not blood[1] and not blood[2]:
#             self.message("O-")
#         elif blood[0] and not blood[1] and blood[2]:
#             self.message("A+")
#         elif blood[0] and not blood[1] and not blood[2]:
#             self.message("A-")
#         elif not blood[0] and blood[1] and blood[2]:
#             self.message("B+")
#         elif not blood[0] and blood[1] and not blood[2]:
#             self.message("B-")
#         elif blood[0] and blood[1] and blood[2]:
#             self.message("AB+")
#         elif blood[0] and blood[1] and not blood[2]:
#             self.message("AB-")

#     def gp(self):
#         for r in ["Anti A", "Anti B", "Anti D", "Control"]:
#             img = cv2.imread(f'p1{r}.png')
#             cv2.imshow(r, img)
#         cv2.waitKey(0)
#         cv2.destroyAllWindows()

#     def autothresh(self):
#         for r in ["Anti A", "Anti B", "Anti D", "Control"]:
#             img = cv2.imread(f'p2{r}.png')
#             cv2.imshow(r, img)
#         cv2.waitKey(0)
#         cv2.destroyAllWindows()

#     def Adapthresh(self):
#         for r in ["Anti A", "Anti B", "Anti D", "Control"]:
#             img = cv2.imread(f'p3{r}.png')
#             cv2.imshow(r, img)
#         cv2.waitKey(0)
#         cv2.destroyAllWindows()

#     def Fill_holes(self):
#         for r in ["Anti A", "Anti B", "Anti D", "Control"]:
#             img = cv2.imread(f'p4{r}.png')
#             cv2.imshow(r, img)
#         cv2.waitKey(0)
#         cv2.destroyAllWindows()

#     def Remove_small_objects(self):
#         for r in ["Anti A", "Anti B", "Anti D", "Control"]:
#             img = cv2.imread(f'p5{r}.png')
#             cv2.imshow(r, img)
#         cv2.waitKey(0)
#         cv2.destroyAllWindows()

#     def Histogram(self):
#         for r in ["Anti A", "Anti B", "Anti D", "Control"]:
#             img = cv2.imread(f'p5{r}.png', 0)
#             plt.hist(img.ravel(), 256, [0, 256])
#             plt.title(f"Histogram for {r}")
#             plt.show()

#     def HSV_Luminance(self):
#         for path in [p1, p2, p3, p4]:
#             img = cv2.imread(path)
#             hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
#             cv2.imshow("HSV", hsv)
#         cv2.waitKey(0)
#         cv2.destroyAllWindows()

#     def stp_full(self, event=None):
#         root.attributes("-fullscreen", False)
#         root.geometry("1020x720")


# while True:
#     if q == 0:
#         break
#     else:
#         root = Tk()
#         root.attributes("-fullscreen", True)
#         app = Login(root)
#         root.bind("<Escape>", app.stp_full)
#         root.mainloop()


from tkinter import *
from tkinter import messagebox, filedialog
from PIL import Image, ImageTk
import cv2
import numpy as np
from matplotlib import pyplot as plt

blood = [False, False, False, False]
q = 1
v = 0
p1 = ''
p2 = ''
p3 = ''
p4 = ''

class Login(Frame):
    def __init__(self, master=None):
        Frame.__init__(self, master)
        self.master = master
        self.init_window()

    def init_window(self):
        self.configure(background='powder blue')
        self.pack(fill=BOTH, expand=1)
        # Change icon path accordingly (safe load)
        try:
            self.master.iconbitmap(r"C:\Users\Prasannakumar\Downloads\Blood-group-Detection-using-python-master (1)\Blood-group-Detection-using-python-master\Blood.ico")
        except Exception:
            # ignore icon load errors on platforms or missing file
            pass

        menu = Menu(self.master)
        self.master.config(menu=menu)

        file = Menu(menu)
        stage = Menu(menu)
        file.add_cascade(label="Process", menu=stage)
        file.add_command(label="Restart", command=self.restart)
        file.add_command(label="Exit", command=self.quit)
        menu.add_cascade(label="File", menu=file)

        stage.add_command(label="Process 1: Green Plane Extraction", command=self.gp)
        stage.add_command(label="Process 2: Auto Threshold", command=self.autothresh)
        stage.add_command(label="Process 3: Adaptive Threshold:Ni Black", command=self.Adapthresh)
        stage.add_command(label="Process 4: Morphology: Fill Holes", command=self.Fill_holes)
        stage.add_command(label="Process 5: Advanced Morphology: Remove small objects", command=self.Remove_small_objects)
        stage.add_command(label="Process 6: Histogram", command=self.Histogram)
        stage.add_command(label="Process 7: Quantification", command=self.HSV_Luminance)

        # Labels
        Label(self, text="Reagent Anti-A", font=("Helvetica", 12)).place(x=160, y=475)
        Label(self, text="Reagent Anti-B", font=("Helvetica", 12)).place(x=480, y=475)
        Label(self, text="Reagent Anti-D", font=("Helvetica", 12)).place(x=780, y=475)
        Label(self, text="Control Reagent", font=("Helvetica", 12)).place(x=1070, y=475)

        # Buttons to choose images
        Button(self, text="Choose Image", command=self.imagesel1).place(x=170, y=500)
        Button(self, text="Choose Image", command=self.imagesel2).place(x=490, y=500)
        Button(self, text="Choose Image", command=self.imagesel3).place(x=790, y=500)
        Button(self, text="Choose Image", command=self.imagesel4).place(x=1080, y=500)

        self.ep = Button(self, text="Process", font=("Helvetica", 12), fg='red', relief=SUNKEN)
        self.ep.place(x=650, y=575)

        # Info label to show detected blood group
        self.info_label = Label(self, text="Detected Blood Group: Unknown", font=("Helvetica", 14), fg='blue')
        self.info_label.place(x=600, y=620)

    def quit(self):
        global q
        q = 0
        root.destroy()

    def restart(self):
        global q
        q = 1
        root.destroy()

    def message(self, msg):
        messagebox.showinfo("Result", msg + " Confirmed")

    def start1(self):
        self.start(p1, "Anti A")
        self.start2()

    def imagesel1(self):
        self.load_image("Anti A", 75, 50, 1)

    def start2(self):
        self.start(p2, "Anti B")
        self.start3()

    def imagesel2(self):
        self.load_image("Anti B", 375, 50, 2)

    def start3(self):
        self.start(p3, "Anti D")
        self.start4()

    def imagesel3(self):
        self.load_image("Anti D", 675, 50, 3)

    def start4(self):
        self.start(p4, "Control")
        self.check()

    def imagesel4(self):
        self.load_image("Control", 975, 50, 4)

    def load_image(self, label, x, y, index):
        global v, p1, p2, p3, p4, blood
        path = filedialog.askopenfilename()
        if not path:
            return  # User cancelled file dialog

        if index == 1:
            p1 = path
        elif index == 2:
            p2 = path
        elif index == 3:
            p3 = path
        elif index == 4:
            p4 = path

        img = Image.open(path)
        img_resized = img.resize((300, 425), Image.LANCZOS)

        photo = ImageTk.PhotoImage(img_resized)
        label_img = Label(self, image=photo)
        label_img.image = photo
        label_img.place(x=x, y=y)

        # Process the image for this reagent immediately
        self.start(path, label)

        # Increment loaded images count if less than 4 already
        if v < 4:
            v += 1

        # After processing all four, check blood group and update info label
        if v == 4:
            self.check()  # shows messagebox popup
            bg_result = self.get_blood_group_string()
            self.info_label.config(text=f"Detected Blood Group: {bg_result}")
            self.ep.configure(relief=RAISED, fg='green', command=self.start1)

    def process1(self, p, r):
        img = cv2.imread(p)
        gi = img[:, :, 1]
        cv2.imwrite("p1" + r + ".png", gi)
        return gi

    def process2(self, p, r):
        gi = self.process1(p, r)
        _, th = cv2.threshold(gi, 0, 255, cv2.THRESH_OTSU)
        cv2.imwrite("p2" + r + ".png", th)

    def process3(self, p, r):
        img = cv2.imread('p2' + r + '.png', 0)
        th4 = cv2.adaptiveThreshold(img, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 14)
        cv2.imwrite("p3" + r + ".png", th4)

    def process4(self, r):
        gi = cv2.imread('p3' + r + '.png', cv2.IMREAD_GRAYSCALE)
        _, gi_th = cv2.threshold(gi, 220, 255, cv2.THRESH_BINARY_INV)
        gi_floodFill = gi_th.copy()
        h, w = gi_th.shape[:2]
        mask = np.zeros((h + 2, w + 2), np.uint8)
        cv2.floodFill(gi_floodFill, mask, (0, 0), 255)
        gi_out = gi_th | cv2.bitwise_not(gi_floodFill)
        cv2.imwrite('p4' + r + '.png', gi_out)

    def process5(self, r):
        img = cv2.imread('p4' + r + '.png')
        kernel = np.ones((5, 5), np.uint8)
        opened = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel)
        closed = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, kernel)
        cv2.imwrite('p5' + r + '.png', closed)

    def process7(self, r):
        img = cv2.imread('p5' + r + '.png', 0)
        img2 = cv2.imread('p1' + r + '.png', 0)
        mask = np.ones(img.shape[:2], np.uint8)
        hist = cv2.calcHist([img2], [0], mask, [256], [0, 256])
        n, s, ss = 0, 0, 0
        for y in hist:
            s += y
            n += 1
        mean = s / n
        for y in hist:
            ss += (y - mean) ** 2
        ss /= n
        sd = abs(ss) ** 0.5
        return 1 if sd < 580 else 0

    def start(self, p, r):
        global blood
        self.process1(p, r)
        self.process2(p, r)
        self.process3(p, r)
        self.process4(r)
        self.process5(r)
        result = self.process7(r)
        idx = ["Anti A", "Anti B", "Anti D", "Control"].index(r)
        blood[idx] = True if result == 1 else False

    def check(self):
        bg_result = self.get_blood_group_string()
        if bg_result == "Invalid":
            self.message("Invalid")
        else:
            self.message(bg_result)

    def get_blood_group_string(self):
        if blood[3]:
            return "Invalid"
        elif not blood[0] and not blood[1] and not blood[2] and not blood[3]:
            return "Invalid"
        elif blood[0] and not blood[1] and not blood[2]:
            return "A"
        elif not blood[0] and blood[1] and not blood[2]:
            return "B"
        elif blood[0] and blood[1] and not blood[2]:
            return "AB"
        elif not blood[0] and not blood[1] and blood[2]:
            return "O"
        elif not blood[0] and not blood[1] and blood[2] and blood[3]:
            return "O"
        else:
            return "Invalid"

    # Dummy methods to complete the menu commands (implement if needed)
    def gp(self):
        pass
    def autothresh(self):
        pass
    def Adapthresh(self):
        pass
    def Fill_holes(self):
        pass
    def Remove_small_objects(self):
        pass
    def Histogram(self):
        pass
    def HSV_Luminance(self):
        pass


if __name__ == '__main__':
    root = Tk()
    root.geometry("1300x680")
    app = Login(root)
    root.mainloop()

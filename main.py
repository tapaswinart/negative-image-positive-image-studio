import tkinter as tk
from tkinter import filedialog, messagebox

from PIL import Image, ImageTk

from converter import convert_negative


class NegativeConverter:

    def __init__(self, root):

        self.root = root

        # =================================================
        # WINDOW
        # =================================================

        self.root.title(
            "Negative → Positive Studio v2.1"
        )

        self.root.geometry(
            "1200x850"
        )

        self.root.minsize(
            1000,
            700
        )

        # =================================================
        # VARIABLES
        # =================================================

        self.image_path = None

        self.original_image = None
        self.converted_image = None

        self.original_tk = None
        self.converted_tk = None

        # Slider variables
        self.brightness = tk.IntVar(
            value=0
        )

        self.contrast = tk.DoubleVar(
            value=1.0
        )

        self.saturation = tk.DoubleVar(
            value=1.0
        )

        self.sharpness = tk.DoubleVar(
            value=1.0
        )

        self.auto_enhance = tk.BooleanVar(
            value=True
        )

        # =================================================
        # BUILD GUI
        # =================================================

        self.create_ui()

    # =====================================================
    # CREATE GUI
    # =====================================================

    def create_ui(self):

        # -------------------------------------------------
        # TITLE
        # -------------------------------------------------

        title = tk.Label(
            self.root,
            text="NEGATIVE → POSITIVE STUDIO",
            font=("Arial", 26, "bold")
        )

        title.pack(
            pady=(15, 3)
        )

        subtitle = tk.Label(
            self.root,
            text="Film Negative Restoration & Enhancement",
            font=("Arial", 11)
        )

        subtitle.pack(
            pady=(0, 10)
        )

        # -------------------------------------------------
        # PREVIEW
        # -------------------------------------------------

        preview_frame = tk.Frame(
            self.root,
            bg="#202020"
        )

        preview_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        # =================================================
        # LEFT
        # =================================================

        left_frame = tk.Frame(
            preview_frame,
            bg="#202020"
        )

        left_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        tk.Label(
            left_frame,
            text="NEGATIVE",
            fg="white",
            bg="#202020",
            font=("Arial", 14, "bold")
        ).pack(
            pady=(0, 8)
        )

        self.original_label = tk.Label(
            left_frame,
            text="No image selected",
            fg="#888888",
            bg="#101010",
            font=("Arial", 12)
        )

        self.original_label.pack(
            fill="both",
            expand=True
        )

        # =================================================
        # RIGHT
        # =================================================

        right_frame = tk.Frame(
            preview_frame,
            bg="#202020"
        )

        right_frame.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        tk.Label(
            right_frame,
            text="POSITIVE",
            fg="white",
            bg="#202020",
            font=("Arial", 14, "bold")
        ).pack(
            pady=(0, 8)
        )

        self.converted_label = tk.Label(
            right_frame,
            text="Converted image will appear here",
            fg="#888888",
            bg="#101010",
            font=("Arial", 12)
        )

        self.converted_label.pack(
            fill="both",
            expand=True
        )

        # =================================================
        # CONTROLS
        # =================================================

        controls = tk.Frame(
            self.root
        )

        controls.pack(
            fill="x",
            padx=30,
            pady=5
        )

        # -------------------------------------------------
        # BRIGHTNESS
        # -------------------------------------------------

        tk.Label(
            controls,
            text="Brightness"
        ).grid(
            row=0,
            column=0,
            padx=5
        )

        tk.Scale(
            controls,
            from_=-100,
            to=100,
            orient="horizontal",
            variable=self.brightness,
            length=180,
            command=self.update_preview
        ).grid(
            row=0,
            column=1,
            padx=5
        )

        # -------------------------------------------------
        # CONTRAST
        # -------------------------------------------------

        tk.Label(
            controls,
            text="Contrast"
        ).grid(
            row=0,
            column=2,
            padx=5
        )

        tk.Scale(
            controls,
            from_=0.5,
            to=2.0,
            resolution=0.05,
            orient="horizontal",
            variable=self.contrast,
            length=180,
            command=self.update_preview
        ).grid(
            row=0,
            column=3,
            padx=5
        )

        # -------------------------------------------------
        # SATURATION
        # -------------------------------------------------

        tk.Label(
            controls,
            text="Saturation"
        ).grid(
            row=1,
            column=0,
            padx=5
        )

        tk.Scale(
            controls,
            from_=0.0,
            to=2.0,
            resolution=0.05,
            orient="horizontal",
            variable=self.saturation,
            length=180,
            command=self.update_preview
        ).grid(
            row=1,
            column=1,
            padx=5
        )

        # -------------------------------------------------
        # SHARPNESS
        # -------------------------------------------------

        tk.Label(
            controls,
            text="Sharpness"
        ).grid(
            row=1,
            column=2,
            padx=5
        )

        tk.Scale(
            controls,
            from_=1.0,
            to=3.0,
            resolution=0.1,
            orient="horizontal",
            variable=self.sharpness,
            length=180,
            command=self.update_preview
        ).grid(
            row=1,
            column=3,
            padx=5
        )

        # -------------------------------------------------
        # AUTO ENHANCE
        # -------------------------------------------------

        tk.Checkbutton(
            controls,
            text="Auto Enhance",
            variable=self.auto_enhance,
            command=self.update_preview
        ).grid(
            row=2,
            column=0,
            columnspan=2,
            pady=5
        )

        # =================================================
        # BUTTONS
        # =================================================

        button_frame = tk.Frame(
            self.root
        )

        button_frame.pack(
            pady=10
        )

        # Select
        tk.Button(
            button_frame,
            text="📷 Select Negative",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10,
            command=self.select_image
        ).pack(
            side="left",
            padx=5
        )

        # Auto Enhance
        tk.Button(
            button_frame,
            text="✨ Auto Enhance",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10,
            command=self.auto_enhance_image
        ).pack(
            side="left",
            padx=5
        )

        # Reset
        tk.Button(
            button_frame,
            text="↻ Reset",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10,
            command=self.reset_controls
        ).pack(
            side="left",
            padx=5
        )

        # Save
        tk.Button(
            button_frame,
            text="💾 Save Positive",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10,
            command=self.save_image
        ).pack(
            side="left",
            padx=5
        )

    # =====================================================
    # SELECT IMAGE
    # =====================================================

    def select_image(self):

        file_path = filedialog.askopenfilename(

            title="Select Negative Photo",

            filetypes=[
                (
                    "Image Files",
                    "*.jpg *.jpeg *.png *.bmp *.tif *.tiff"
                ),
                (
                    "All Files",
                    "*.*"
                )
            ]
        )

        if not file_path:
            return

        try:

            self.image_path = file_path

            self.original_image = Image.open(
                file_path
            ).convert("RGB")

            self.show_original()

            self.update_preview()

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # =====================================================
    # UPDATE PREVIEW
    # =====================================================

    def update_preview(self, value=None):

        if self.image_path is None:
            return

        try:

            self.converted_image = convert_negative(

                self.image_path,

                brightness=self.brightness.get(),

                contrast=self.contrast.get(),

                saturation=self.saturation.get(),

                sharpness=self.sharpness.get(),

                auto_enhance=self.auto_enhance.get()
            )

            self.show_converted()

        except Exception as error:

            messagebox.showerror(
                "Conversion Error",
                str(error)
            )

    # =====================================================
    # SHOW ORIGINAL
    # =====================================================

    def show_original(self):

        if self.original_image is None:
            return

        image = self.original_image.copy()

        image.thumbnail(
            (520, 400),
            Image.Resampling.LANCZOS
        )

        self.original_tk = ImageTk.PhotoImage(
            image
        )

        self.original_label.configure(
            image=self.original_tk,
            text=""
        )

    # =====================================================
    # SHOW CONVERTED
    # =====================================================

    def show_converted(self):

        if self.converted_image is None:
            return

        image = self.converted_image.copy()

        image.thumbnail(
            (520, 400),
            Image.Resampling.LANCZOS
        )

        self.converted_tk = ImageTk.PhotoImage(
            image
        )

        self.converted_label.configure(
            image=self.converted_tk,
            text=""
        )

    # =====================================================
    # AUTO ENHANCE BUTTON
    # =====================================================

    def auto_enhance_image(self):

        if self.image_path is None:

            messagebox.showwarning(
                "No Image",
                "Please select a negative image first."
            )

            return

        self.brightness.set(
            0
        )

        self.contrast.set(
            1.0
        )

        self.saturation.set(
            1.0
        )

        self.sharpness.set(
            1.5
        )

        self.auto_enhance.set(
            True
        )

        self.update_preview()

    # =====================================================
    # RESET
    # =====================================================

    def reset_controls(self):

        self.brightness.set(
            0
        )

        self.contrast.set(
            1.0
        )

        self.saturation.set(
            1.0
        )

        self.sharpness.set(
            1.0
        )

        self.auto_enhance.set(
            True
        )

        self.update_preview()

    # =====================================================
    # SAVE
    # =====================================================

    def save_image(self):

        if self.converted_image is None:

            messagebox.showwarning(
                "No Image",
                "Please select and convert an image first."
            )

            return

        file_path = filedialog.asksaveasfilename(

            title="Save Positive Image",

            defaultextension=".jpg",

            filetypes=[
                (
                    "JPEG Image",
                    "*.jpg"
                ),
                (
                    "PNG Image",
                    "*.png"
                )
            ]
        )

        if not file_path:
            return

        try:

            if file_path.lower().endswith(
                ".png"
            ):

                self.converted_image.save(
                    file_path,
                    format="PNG"
                )

            else:

                self.converted_image.save(
                    file_path,
                    format="JPEG",
                    quality=95
                )

            messagebox.showinfo(
                "Saved",
                "Positive image saved successfully!\n\n"
                + file_path
            )

        except Exception as error:

            messagebox.showerror(
                "Save Error",
                str(error)
            )


# =========================================================
# START APPLICATION
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = NegativeConverter(
        root
    )

    root.mainloop()
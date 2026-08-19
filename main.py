import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from PIL import Image, ImageTk

from converter import convert_negative


class NegativeConverter:

    def __init__(self, root):

        self.root = root

        # =================================================
        # WINDOW
        # =================================================

        self.root.title(
            "Negative → Positive Studio v2.2"
        )

        self.root.geometry(
            "1200x850"
        )

        self.root.minsize(
            1000,
            700
        )

        # =================================================
        # IMAGE DATA
        # =================================================

        self.image_path = None

        self.original_image = None
        self.converted_image = None

        self.original_tk = None
        self.converted_tk = None

        # =================================================
        # V2.1 CONTROLS
        # =================================================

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

        self.create_ui()

    # =====================================================
    # GUI
    # =====================================================

    def create_ui(self):

        # -------------------------------------------------
        # TITLE
        # -------------------------------------------------

        tk.Label(
            self.root,
            text="NEGATIVE → POSITIVE STUDIO",
            font=("Arial", 26, "bold")
        ).pack(
            pady=(15, 3)
        )

        tk.Label(
            self.root,
            text="Batch Negative Conversion Studio v2.2",
            font=("Arial", 11)
        ).pack(
            pady=(0, 10)
        )

        # -------------------------------------------------
        # PREVIEW
        # -------------------------------------------------

        preview = tk.Frame(
            self.root,
            bg="#202020"
        )

        preview.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        # =================================================
        # LEFT - NEGATIVE
        # =================================================

        left = tk.Frame(
            preview,
            bg="#202020"
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        tk.Label(
            left,
            text="NEGATIVE",
            fg="white",
            bg="#202020",
            font=("Arial", 14, "bold")
        ).pack(
            pady=8
        )

        self.original_label = tk.Label(
            left,
            text="No image selected",
            fg="#888888",
            bg="#101010"
        )

        self.original_label.pack(
            fill="both",
            expand=True
        )

        # =================================================
        # RIGHT - POSITIVE
        # =================================================

        right = tk.Frame(
            preview,
            bg="#202020"
        )

        right.pack(
            side="right",
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        tk.Label(
            right,
            text="POSITIVE",
            fg="white",
            bg="#202020",
            font=("Arial", 14, "bold")
        ).pack(
            pady=8
        )

        self.converted_label = tk.Label(
            right,
            text="Converted image will appear here",
            fg="#888888",
            bg="#101010"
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
            padx=25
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
            length=170,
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
            length=170,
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
            length=170,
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
            length=170,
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
        # PROGRESS AREA
        # =================================================

        progress_frame = tk.Frame(
            self.root
        )

        progress_frame.pack(
            fill="x",
            padx=30,
            pady=5
        )

        self.status_label = tk.Label(
            progress_frame,
            text="Ready",
            font=("Arial", 10)
        )

        self.status_label.pack()

        self.progress = ttk.Progressbar(
            progress_frame,
            orient="horizontal",
            mode="determinate"
        )

        self.progress.pack(
            fill="x",
            pady=5
        )

        # =================================================
        # BUTTONS
        # =================================================

        buttons = tk.Frame(
            self.root
        )

        buttons.pack(
            pady=10
        )

        # -------------------------------------------------
        # Select single image
        # -------------------------------------------------

        tk.Button(
            buttons,
            text="📷 Select Negative",
            font=("Arial", 11, "bold"),
            padx=18,
            pady=10,
            command=self.select_image
        ).pack(
            side="left",
            padx=5
        )

        # -------------------------------------------------
        # Save single image
        # -------------------------------------------------

        tk.Button(
            buttons,
            text="💾 Save Positive",
            font=("Arial", 11, "bold"),
            padx=18,
            pady=10,
            command=self.save_image
        ).pack(
            side="left",
            padx=5
        )

        # -------------------------------------------------
        # Select folder
        # -------------------------------------------------

        tk.Button(
            buttons,
            text="📁 Select Folder",
            font=("Arial", 11, "bold"),
            padx=18,
            pady=10,
            command=self.select_folder
        ).pack(
            side="left",
            padx=5
        )

        # -------------------------------------------------
        # Convert folder
        # -------------------------------------------------

        tk.Button(
            buttons,
            text="⚡ Convert All",
            font=("Arial", 11, "bold"),
            padx=18,
            pady=10,
            command=self.convert_folder
        ).pack(
            side="left",
            padx=5
        )

        # -------------------------------------------------
        # Reset
        # -------------------------------------------------

        tk.Button(
            buttons,
            text="↻ Reset",
            font=("Arial", 11, "bold"),
            padx=18,
            pady=10,
            command=self.reset
        ).pack(
            side="left",
            padx=5
        )

    # =====================================================
    # SELECT SINGLE IMAGE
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

            self.status_label.config(
                text="Single image loaded"
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # =====================================================
    # UPDATE SINGLE IMAGE PREVIEW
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
            (550, 400),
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
            (550, 400),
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
    # SAVE SINGLE IMAGE
    # =====================================================

    def save_image(self):

        if self.converted_image is None:

            messagebox.showwarning(
                "No Image",
                "Please convert an image first."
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
                ),
                (
                    "TIFF Image",
                    "*.tiff"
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
                    "PNG"
                )

            elif file_path.lower().endswith(
                ".tiff"
            ):

                self.converted_image.save(
                    file_path,
                    "TIFF"
                )

            else:

                self.converted_image.save(
                    file_path,
                    "JPEG",
                    quality=98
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

    # =====================================================
    # SELECT FOLDER
    # =====================================================

    def select_folder(self):

        folder = filedialog.askdirectory(
            title="Select Folder Containing Negatives"
        )

        if not folder:
            return

        self.batch_folder = folder

        self.status_label.config(
            text="Folder selected: "
            + folder
        )

    # =====================================================
    # CONVERT FOLDER
    # =====================================================

    def convert_folder(self):

        if not hasattr(
            self,
            "batch_folder"
        ):

            messagebox.showwarning(
                "No Folder",
                "Please select a folder first."
            )

            return

        folder = self.batch_folder

        supported_extensions = (
            ".jpg",
            ".jpeg",
            ".png",
            ".bmp",
            ".tif",
            ".tiff"
        )

        files = []

        for filename in os.listdir(folder):

            full_path = os.path.join(
                folder,
                filename
            )

            if not os.path.isfile(
                full_path
            ):
                continue

            if filename.lower().endswith(
                supported_extensions
            ):

                files.append(
                    full_path
                )

        # -------------------------------------------------
        # No images
        # -------------------------------------------------

        if not files:

            messagebox.showwarning(
                "No Images",
                "No supported image files were found."
            )

            return

        # -------------------------------------------------
        # Confirm
        # -------------------------------------------------

        answer = messagebox.askyesno(

            "Convert Images",

            f"Found {len(files)} image(s).\n\n"
            "Convert all of them?"
        )

        if not answer:
            return

        # -------------------------------------------------
        # Create output folder
        # -------------------------------------------------

        output_folder = os.path.join(
            folder,
            "Converted"
        )

        os.makedirs(
            output_folder,
            exist_ok=True
        )

        # -------------------------------------------------
        # Progress
        # -------------------------------------------------

        total = len(files)

        self.progress["maximum"] = total

        self.progress["value"] = 0

        successful = 0

        failed = []

        # -------------------------------------------------
        # Process
        # -------------------------------------------------

        for index, input_path in enumerate(
            files,
            start=1
        ):

            filename = os.path.basename(
                input_path
            )

            self.status_label.config(
                text=f"Converting {index}/{total}: {filename}"
            )

            self.root.update_idletasks()

            try:

                # Convert using current v2.1 settings
                converted = convert_negative(

                    input_path,

                    brightness=self.brightness.get(),

                    contrast=self.contrast.get(),

                    saturation=self.saturation.get(),

                    sharpness=self.sharpness.get(),

                    auto_enhance=self.auto_enhance.get()
                )

                # -------------------------------------------------
                # Output filename
                # -------------------------------------------------

                name, _ = os.path.splitext(
                    filename
                )

                output_path = os.path.join(
                    output_folder,
                    name + "_positive.jpg"
                )

                # -------------------------------------------------
                # Save
                # -------------------------------------------------

                converted.save(
                    output_path,
                    "JPEG",
                    quality=98
                )

                successful += 1

            except Exception as error:

                failed.append(
                    f"{filename}: {error}"
                )

            # Update progress
            self.progress["value"] = index

            self.root.update_idletasks()

        # =================================================
        # COMPLETE
        # =================================================

        self.status_label.config(
            text=f"Completed: {successful}/{total}"
        )

        # -------------------------------------------------
        # Result message
        # -------------------------------------------------

        if failed:

            failure_text = "\n".join(
                failed[:10]
            )

            if len(failed) > 10:

                failure_text += (
                    "\n...and more."
                )

            messagebox.showwarning(

                "Batch Conversion Complete",

                f"Successfully converted: "
                f"{successful}\n"

                f"Failed: "
                f"{len(failed)}\n\n"

                f"Output folder:\n"
                f"{output_folder}\n\n"

                f"Failures:\n"
                f"{failure_text}"
            )

        else:

            messagebox.showinfo(

                "Batch Conversion Complete",

                f"Successfully converted "
                f"{successful} image(s).\n\n"

                f"Output folder:\n"
                f"{output_folder}"
            )

    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        self.brightness.set(0)

        self.contrast.set(1.0)

        self.saturation.set(1.0)

        self.sharpness.set(1.0)

        self.auto_enhance.set(True)

        self.progress["value"] = 0

        self.status_label.config(
            text="Ready"
        )

        self.update_preview()


# =========================================================
# START APPLICATION
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = NegativeConverter(
        root
    )

    root.mainloop()
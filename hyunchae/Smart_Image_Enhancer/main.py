"""
Smart Image Enhancer
A desktop image editor built with Python, Tkinter, OpenCV, NumPy, and Pillow.
Run with: py -3.14 main.py
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageTk


class SmartImageEnhancer:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Image Enhancer")
        self.root.geometry("1180x780")
        self.root.minsize(900, 650)
        self.root.configure(bg="#f3f5f8")

        self.original = None
        self.processed = None
        self.preview_photo = None
        self.effect = "normal"

        self.brightness = tk.IntVar(value=0)
        self.contrast = tk.DoubleVar(value=1.0)
        self.saturation = tk.DoubleVar(value=1.0)
        self.sharpness = tk.DoubleVar(value=0.0)

        self._build_ui()
        self._update_buttons_state(False)

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#203a5f", height=78)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(
            header,
            text="Smart Image Enhancer",
            font=("Arial", 22, "bold"),
            fg="white",
            bg="#203a5f",
        ).pack(anchor="w", padx=24, pady=(12, 0))

        tk.Label(
            header,
            text="OpenCV 기반 이미지 보정 및 처리 프로그램",
            font=("Arial", 10),
            fg="#dce6f2",
            bg="#203a5f",
        ).pack(anchor="w", padx=26)

        toolbar = tk.Frame(self.root, bg="#f3f5f8")
        toolbar.pack(fill="x", padx=18, pady=12)

        self.open_btn = ttk.Button(
            toolbar, text="사진 불러오기", command=self.open_image
        )
        self.open_btn.pack(side="left", padx=(0, 8))

        self.save_btn = ttk.Button(
            toolbar, text="결과 저장", command=self.save_image
        )
        self.save_btn.pack(side="left", padx=8)

        self.reset_btn = ttk.Button(
            toolbar, text="초기화", command=self.reset_controls
        )
        self.reset_btn.pack(side="left", padx=8)

        self.file_label = tk.Label(
            toolbar,
            text="이미지를 불러와 주세요.",
            bg="#f3f5f8",
            fg="#536273",
            font=("Arial", 10),
        )
        self.file_label.pack(side="right")

        main = tk.Frame(self.root, bg="#f3f5f8")
        main.pack(fill="both", expand=True, padx=18, pady=(0, 16))

        preview_card = tk.Frame(main, bg="white", bd=1, relief="solid")
        preview_card.pack(side="left", fill="both", expand=True, padx=(0, 12))

        tk.Label(
            preview_card,
            text="보정 결과 미리보기",
            bg="white",
            fg="#203a5f",
            font=("Arial", 13, "bold"),
        ).pack(anchor="w", padx=14, pady=12)

        self.preview = tk.Label(
            preview_card,
            text="사진 불러오기를 눌러\n이미지를 선택하세요.",
            bg="#edf1f6",
            fg="#738096",
            font=("Arial", 14),
            justify="center",
        )
        self.preview.pack(fill="both", expand=True, padx=14, pady=(0, 14))

        controls = tk.Frame(main, bg="white", bd=1, relief="solid", width=300)
        controls.pack(side="right", fill="y")
        controls.pack_propagate(False)

        tk.Label(
            controls,
            text="보정 도구",
            bg="white",
            fg="#203a5f",
            font=("Arial", 13, "bold"),
        ).pack(anchor="w", padx=16, pady=(14, 10))

        self._add_slider(controls, "밝기", self.brightness, -100, 100, 1)
        self._add_slider(controls, "대비", self.contrast, 0.5, 2.0, 0.05)
        self._add_slider(controls, "채도", self.saturation, 0.0, 2.0, 0.05)
        self._add_slider(controls, "선명도", self.sharpness, 0.0, 3.0, 0.1)

        ttk.Separator(controls).pack(fill="x", padx=14, pady=10)

        tk.Label(
            controls,
            text="이미지 효과",
            bg="white",
            fg="#203a5f",
            font=("Arial", 11, "bold"),
        ).pack(anchor="w", padx=16, pady=(0, 8))

        effects = [
            ("기본", "normal"),
            ("흑백", "grayscale"),
            ("블러", "blur"),
            ("윤곽선 추출", "edges"),
            ("자동 보정", "auto"),
        ]
        self.effect_buttons = []
        for label, value in effects:
            button = ttk.Button(
                controls,
                text=label,
                command=lambda selected=value: self.set_effect(selected),
            )
            button.pack(fill="x", padx=16, pady=3)
            self.effect_buttons.append(button)

        ttk.Separator(controls).pack(fill="x", padx=14, pady=10)

        self.status = tk.Label(
            controls,
            text="상태: 대기 중",
            bg="white",
            fg="#66758a",
            font=("Arial", 9),
            wraplength=260,
            justify="left",
        )
        self.status.pack(anchor="w", padx=16, pady=(0, 12))

        for variable in (
            self.brightness,
            self.contrast,
            self.saturation,
            self.sharpness,
        ):
            variable.trace_add("write", self._on_setting_changed)

    def _add_slider(self, parent, label, variable, minimum, maximum, resolution):
        section = tk.Frame(parent, bg="white")
        section.pack(fill="x", padx=14, pady=5)

        tk.Label(
            section,
            text=label,
            bg="white",
            fg="#334155",
            font=("Arial", 10, "bold"),
        ).pack(anchor="w")

        scale = tk.Scale(
            section,
            variable=variable,
            from_=minimum,
            to=maximum,
            resolution=resolution,
            orient="horizontal",
            showvalue=True,
            length=255,
            bg="white",
            highlightthickness=0,
            troughcolor="#dbe4ef",
            activebackground="#4776a8",
        )
        scale.pack(fill="x")

    def _update_buttons_state(self, enabled):
        state = "normal" if enabled else "disabled"
        self.save_btn.configure(state=state)
        self.reset_btn.configure(state=state)
        for button in self.effect_buttons:
            button.configure(state=state)

    def open_image(self):
        path = filedialog.askopenfilename(
            title="이미지 선택",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.tif *.tiff *.webp"),
                ("All files", "*.*"),
            ],
        )
        if not path:
            return

        try:
            # Pillow reads Windows paths (including Korean characters) reliably.
            with Image.open(path) as pil_image:
                rgb_image = np.array(pil_image.convert("RGB"))

            image = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)
        except Exception as exc:
            messagebox.showerror(
                "파일 오류",
                f"이미지를 읽을 수 없습니다.\n\n상세 오류: {exc}",
            )
            return

        self.original = image
        self.file_label.configure(text=Path(path).name)
        self.effect = "normal"
        self.reset_controls()
        self._update_buttons_state(True)
        self.status.configure(
            text=(
                "상태: 이미지 불러오기 완료\n"
                f"크기: {image.shape[1]} × {image.shape[0]}"
            )
        )
        self.update_preview()

    def _on_setting_changed(self, *_):
        if self.original is not None:
            self.update_preview()

    def set_effect(self, effect):
        self.effect = effect
        self.update_preview()

    def reset_controls(self):
        self.effect = "normal"
        self.brightness.set(0)
        self.contrast.set(1.0)
        self.saturation.set(1.0)
        self.sharpness.set(0.0)
        if self.original is not None:
            self.update_preview()

    def process_image(self):
        image = self.original.copy()

        alpha = float(self.contrast.get())
        beta = int(self.brightness.get())
        image = cv2.convertScaleAbs(image, alpha=alpha, beta=beta)

        saturation = float(self.saturation.get())
        if saturation != 1.0:
            hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV).astype(np.float32)
            hsv[:, :, 1] = np.clip(hsv[:, :, 1] * saturation, 0, 255)
            image = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)

        amount = float(self.sharpness.get())
        if amount > 0:
            blurred = cv2.GaussianBlur(image, (0, 0), 2)
            image = cv2.addWeighted(image, 1.0 + amount, blurred, -amount, 0)

        if self.effect == "grayscale":
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            image = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
        elif self.effect == "blur":
            image = cv2.GaussianBlur(image, (15, 15), 0)
        elif self.effect == "edges":
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            edges = cv2.Canny(gray, 80, 160)
            image = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
        elif self.effect == "auto":
            lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
            lightness, channel_a, channel_b = cv2.split(lab)
            clahe = cv2.createCLAHE(
                clipLimit=2.0,
                tileGridSize=(8, 8),
            )
            lightness = clahe.apply(lightness)
            image = cv2.cvtColor(
                cv2.merge((lightness, channel_a, channel_b)),
                cv2.COLOR_LAB2BGR,
            )

        return image

    def update_preview(self):
        if self.original is None:
            return

        try:
            self.processed = self.process_image()
            height, width = self.processed.shape[:2]

            preview_width = max(300, self.preview.winfo_width() - 20)
            preview_height = max(250, self.preview.winfo_height() - 20)
            scale = min(preview_width / width, preview_height / height, 1.0)
            display_width = max(1, int(width * scale))
            display_height = max(1, int(height * scale))

            rgb = cv2.cvtColor(self.processed, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(rgb).resize(
                (display_width, display_height),
                Image.Resampling.LANCZOS,
            )
            self.preview_photo = ImageTk.PhotoImage(pil_image)
            self.preview.configure(image=self.preview_photo, text="")
            self.status.configure(
                text=(
                    "상태: 미리보기 갱신 완료\n"
                    f"원본 크기: {width} × {height}"
                )
            )
        except Exception as exc:
            messagebox.showerror(
                "처리 오류",
                f"이미지 처리 중 문제가 발생했습니다.\n{exc}",
            )

    def save_image(self):
        if self.processed is None:
            return

        path = filedialog.asksaveasfilename(
            title="보정 이미지 저장",
            defaultextension=".jpg",
            filetypes=[
                ("JPEG", "*.jpg"),
                ("PNG", "*.png"),
                ("BMP", "*.bmp"),
            ],
            initialfile="enhanced_image.jpg",
        )
        if not path:
            return

        try:
            extension = Path(path).suffix.lower()
            if extension not in (".jpg", ".jpeg", ".png", ".bmp"):
                path += ".jpg"
                extension = ".jpg"

            # Encode first, then write bytes to support Korean Windows paths.
            success, encoded = cv2.imencode(extension, self.processed)
            if not success:
                raise OSError("이미지를 인코딩하지 못했습니다.")
            encoded.tofile(path)

            self.status.configure(
                text=f"상태: 저장 완료\n{Path(path).name}"
            )
            messagebox.showinfo(
                "저장 완료",
                f"이미지를 저장했습니다.\n{path}",
            )
        except Exception as exc:
            messagebox.showerror(
                "저장 오류",
                f"이미지를 저장하지 못했습니다.\n{exc}",
            )


def main():
    root = tk.Tk()
    SmartImageEnhancer(root)
    root.mainloop()


if __name__ == "__main__":
    main()

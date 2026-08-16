import cv2
import numpy as np
from PIL import Image


def convert_negative(
    input_path,
    brightness=0,
    contrast=1.0,
    saturation=1.0,
    sharpness=1.0,
    auto_enhance=True
):
    """
    Convert a negative photograph into a positive PIL Image.

    Parameters
    ----------
    input_path : str
        Path to the negative image.

    brightness : int
        Brightness adjustment from -100 to +100.

    contrast : float
        Contrast multiplier.

    saturation : float
        Saturation multiplier.

    sharpness : float
        Sharpening strength.

    auto_enhance : bool
        Apply automatic color and contrast correction.
    """

    # =================================================
    # 1. READ IMAGE
    # =================================================

    image = cv2.imread(input_path)

    if image is None:
        raise ValueError(
            "Could not read the selected image."
        )

    # OpenCV BGR -> RGB
    image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )

    # =================================================
    # 2. NEGATIVE -> POSITIVE
    # =================================================

    img = image.astype(
        np.float32
    ) / 255.0

    positive = 1.0 - img

    # =================================================
    # 3. AUTOMATIC COLOR CORRECTION
    # =================================================

    if auto_enhance:

        corrected = np.zeros_like(
            positive
        )

        for channel in range(3):

            ch = positive[:, :, channel]

            low = np.percentile(
                ch,
                1
            )

            high = np.percentile(
                ch,
                99
            )

            if high > low:

                corrected[:, :, channel] = np.clip(
                    (ch - low) /
                    (high - low),
                    0,
                    1
                )

            else:

                corrected[:, :, channel] = ch

        positive = corrected

    # =================================================
    # 4. FLOAT -> 8 BIT
    # =================================================

    result = np.clip(
        positive * 255,
        0,
        255
    ).astype(
        np.uint8
    )

    # =================================================
    # 5. AUTO CONTRAST
    # =================================================

    if auto_enhance:

        lab = cv2.cvtColor(
            result,
            cv2.COLOR_RGB2LAB
        )

        l, a, b = cv2.split(
            lab
        )

        clahe = cv2.createCLAHE(
            clipLimit=2.0,
            tileGridSize=(8, 8)
        )

        l = clahe.apply(l)

        lab = cv2.merge(
            (l, a, b)
        )

        result = cv2.cvtColor(
            lab,
            cv2.COLOR_LAB2RGB
        )

    # =================================================
    # 6. BRIGHTNESS
    # =================================================

    if brightness != 0:

        result = cv2.convertScaleAbs(
            result,
            alpha=1.0,
            beta=brightness
        )

    # =================================================
    # 7. CONTRAST
    # =================================================

    if contrast != 1.0:

        result_float = result.astype(
            np.float32
        )

        result_float = (
            (result_float - 127.5)
            * contrast
            + 127.5
        )

        result = np.clip(
            result_float,
            0,
            255
        ).astype(
            np.uint8
        )

    # =================================================
    # 8. SATURATION
    # =================================================

    if saturation != 1.0:

        hsv = cv2.cvtColor(
            result,
            cv2.COLOR_RGB2HSV
        )

        hsv_float = hsv.astype(
            np.float32
        )

        hsv_float[:, :, 1] *= saturation

        hsv_float[:, :, 1] = np.clip(
            hsv_float[:, :, 1],
            0,
            255
        )

        hsv = hsv_float.astype(
            np.uint8
        )

        result = cv2.cvtColor(
            hsv,
            cv2.COLOR_HSV2RGB
        )

    # =================================================
    # 9. SHARPNESS
    # =================================================

    if sharpness > 1.0:

        blurred = cv2.GaussianBlur(
            result,
            (0, 0),
            2
        )

        amount = sharpness - 1.0

        result = cv2.addWeighted(
            result,
            1.0 + amount,
            blurred,
            -amount,
            0
        )

    # =================================================
    # 10. RETURN PIL IMAGE
    # =================================================

    return Image.fromarray(
        result
    )
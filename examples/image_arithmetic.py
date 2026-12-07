"""Show why intensity arithmetic needs a safe intermediate dtype."""
import numpy as np


def adjust_brightness(image, delta):
    if image.dtype != np.uint8:
        raise TypeError('Expected uint8 pixel values')
    return np.clip(image.astype(np.float64) + delta, 0, 255).astype(np.uint8)


def main():
    image = np.array([[0, 10, 250, 255]], dtype=np.uint8)
    np.testing.assert_array_equal(adjust_brightness(image, 20), [[20, 30, 255, 255]])
    np.testing.assert_array_equal(adjust_brightness(image, -20), [[0, 0, 230, 235]])
    print('Original:', image)
    print('Brightened:', adjust_brightness(image, 20))
    print('Darkened:', adjust_brightness(image, -20))


if __name__ == '__main__':
    main()

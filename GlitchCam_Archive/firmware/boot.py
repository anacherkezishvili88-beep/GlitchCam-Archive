# =====================================================================
#  GlitchCam: boot.py
#  Runs once at power-up, before code.py.
#  CircuitPython lets only ONE side write to the CIRCUITPY drive:
#    - Plug in normally          -> CAMERA MODE: the camera can save photos,
#                                   the computer sees the drive read-only.
#    - Hold SHUTTER while plugging in -> EDIT MODE: the computer can edit
#                                   files / delete photos, the camera can't save.
# =====================================================================
import board
import digitalio
import storage

# Hold the shutter button while plugging in = edit mode (Mac can edit files)
# Plug in normally = camera mode (camera can save photos)
btn = digitalio.DigitalInOut(board.D13)
btn.switch_to_input(pull=digitalio.Pull.UP)
if btn.value:   # shutter NOT pressed
    storage.remount("/", readonly=False)

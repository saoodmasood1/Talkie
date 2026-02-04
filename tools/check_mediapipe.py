# Quick check for MediaPipe availability
try:
    import mediapipe as mp
    print('MEDIAPIPE_OK', mp.__version__)
except Exception as e:
    print('MEDIAPIPE_IMPORT_ERROR')
    import traceback
    traceback.print_exc()

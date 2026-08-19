from roboflow import Roboflow


# --- Tus líneas de Roboflow (ya las tienes con tu API key) ---
rf = Roboflow(api_key="2SrhFyKtxYym1MR27P8j")
project = rf.workspace("cuauhtemoc16sb-gmail-com").project("my-first-project-tyvhm")
version = project.version(2)
dataset = version.download("yolov11")

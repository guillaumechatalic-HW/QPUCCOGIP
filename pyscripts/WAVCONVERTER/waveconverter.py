import wave
import glob
from natsort import natsorted
import os

folderToConvert = "C:\\GITFOLDER\\qpuccogip\\pyscripts\\WAVCONVERTER\\LEPERS\\WAV\\FIN"
audioFiles = natsorted(glob.glob(folderToConvert + "/*.wav"))

for input_wav in audioFiles:
    array_name = os.path.basename(input_wav).split('.')[0]
    output_c = array_name + ".c"
    # === Ouverture du fichier WAV ===
    with wave.open(input_wav, "rb") as wav:
        nchannels = wav.getnchannels()
        sampwidth = wav.getsampwidth()
        framerate = wav.getframerate()
        nframes = wav.getnframes()

        print(f"Canaux : {nchannels}")
        print(f"Profondeur : {sampwidth * 8} bits")
        print(f"Fréquence : {framerate} Hz")
        print(f"Nombre d'échantillons : {nframes}")

        if nchannels != 1:
            raise ValueError("Le fichier doit être mono")
        if sampwidth != 1:
            raise ValueError("Le fichier doit être en PCM 8 bits")

        audio_bytes = wav.readframes(nframes)

    # === Génération du fichier C ===
    with open(output_c, "w") as f:
        f.write("#include <stdint.h>\n\n")

        f.write(f"const uint8_t {array_name}[] = {{\n")

        for i in range(0, len(audio_bytes), 16):
            chunk = ", ".join(str(b) for b in audio_bytes[i:i + 16])
            f.write(f"    {chunk}")
            f.write(",\n" if i + 16 < len(audio_bytes) else "\n")

        f.write("};\n")
        f.write(f"const unsigned int {array_name}_len = sizeof({array_name});\n")

    print(f"✅ Fichier '{output_c}' généré avec succès.")
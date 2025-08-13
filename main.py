import fasttext
import glob


model = fasttext.load_model("lid.176.bin")

files = glob.glob("*.pht")

for file in files:
    with open(file, "r", encoding="utf-8") as f:
        text = f.read()

    label, confidence = model.predict(text, k=1)
    lang = label[0].replace("__label__", "")
    conf = confidence[0]

    print(f"{file} → Til: {lang}, Ehtimollik: {conf:.2f}")

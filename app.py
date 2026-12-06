from flask import Flask, render_template

app = Flask(__name__)

# Dizionario con i testi approfonditi per ogni argomento
approfondimenti_dati = {
    "combustibili": {
        "titolo": "🏭 Approfondimento: Combustibili fossili e Effetto Serra",
        "sottotitolo": "Perché bruciare petrolio e carbone sta cambiando il clima",
        "testo": "Quando bruciamo carbone, petrolio o gas metano per produrre elettricità o far muovere le auto, liberiamo carbonio che era rimasto intrappolato sottoterra per milioni di anni. Questo gas forma una specie di 'coperta' intorno alla Terra (effetto serra) che trattiene il calore del Sole, causando lo scioglimento dei ghiacciai ed eventi meteo estremi.",
        "dato_chiave": "Il settore dei trasporti e dell'energia produce oltre il 70% delle emissioni globali di gas serra."
    },
    "plastica": {
        "titolo": "🥤 Approfondimento: L'invasione delle Microplastiche",
        "sottotitolo": "Il viaggio invisibile della plastica negli oceani",
        "testo": "Una bottiglia di plastica abbandonata impiega fino a 450 anni per degradarsi. Con il sole e le onde, si frantuma in pezzi piccolissimi chiamati microplastiche (più piccole di 5 millimetri). Nell'Oceano Pacifico esiste addirittura un'enorme isola di rifiuti chiamata 'Great Pacific Garbage Patch', grande più di tre volte la Francia.",
        "dato_chiave": "Ogni anno finiscono negli oceani circa 8-10 milioni di tonnellate di plastica."
    },
    "deforestazione": {
        "titolo": "🌳 Approfondimento: La perdita delle Foreste",
        "sottotitolo": "Cosa succede quando abbattiamo i polmoni verdi",
        "testo": "Gli alberi assorbono anidride carbonica durante la fotosintesi e producono ossigeno. Quando una foresta viene abbattuta o incendiata, non solo smette di assorbire CO₂, ma rilascia nell'aria tutto il carbonio che aveva immagazzinato nel legno, oltre a distruggere l'habitat di migliaia di specie animali.",
        "dato_chiave": "Ogni minuto nel mondo sparisce una superficie di foresta equivalente a circa 15 campi da calcio."
    },
    "acqua": {
        "titolo": "🧪 Approfondimento: L'inquinamento delle Acque",
        "sottotitolo": "Fiumi, laghi e falde acquifere in pericolo",
        "testo": "I fertilizzanti chimici usati in agricoltura e gli scarichi industriali non depurati finiscono con la pioggia nei fiumi e poi nel mare. Queste sostanze favoriscono la crescita anomala di alghe che consumano tutto l'ossigeno nell'acqua, creando delle 'zone morte' dove pesci e piante marine non possono sopravvivere.",
        "dato_chiave": "Meno dell'1% dell'acqua sulla Terra è acqua dolce facilmente accessibile e potabile."
    }
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/soluzioni')
def soluzioni():
    return render_template('soluzioni.html')

@app.route('/approfondimento/<argomento>')
def approfondimento(argomento):
    dati = approfondimenti_dati.get(argomento)
    return render_template('approfondimento.html', dati=dati)

if __name__ == '__main__':
    app.run(debug=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
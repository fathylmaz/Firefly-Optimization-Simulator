import numpy as np
from flask import Flask, render_template, request, jsonify
from firefly_algorithm import FireflyAlgorithm

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

# Yardımcı Fonksiyon: Matematiksel formülleri burada da tanımlıyoruz ki haritayı çizebilelim
def calculate_z(x, y, func_name):
    if func_name == 'rastrigin':
        return 20 + (x**2 - 10 * np.cos(2 * np.pi * x)) + (y**2 - 10 * np.cos(2 * np.pi * y))
    elif func_name == 'ackley':
        term1 = -20 * np.exp(-0.2 * np.sqrt(0.5 * (x**2 + y**2)))
        term2 = -np.exp(0.5 * (np.cos(2 * np.pi * x) + np.cos(2 * np.pi * y)))
        return term1 + term2 + np.e + 20
    else: # sphere
        return x**2 + y**2

@app.route('/get_landscape', methods=['POST'])
def get_landscape():
    data = request.json
    func_name = data.get('func_name', 'sphere')
    
    # Fonksiyona göre sınırları ayarla
    if func_name == 'rastrigin':
        bound = 5.12
    elif func_name == 'ackley':
        bound = 5
    else:
        bound = 5

    # Harita verisini oluştur
    x = np.linspace(-bound, bound, 100)
    y = np.linspace(-bound, bound, 100)
    X, Y = np.meshgrid(x, y)
    Z = calculate_z(X, Y, func_name)
    
    return jsonify({
        'x': x.tolist(),
        'y': y.tolist(),
        'z': Z.tolist(),
        'range': [-bound, bound]
    })

@app.route('/run_algorithm', methods=['POST'])
def run_algorithm():
    data = request.json
    pop_size = int(data.get('pop_size', 20))
    max_iter = int(data.get('max_iter', 50))
    alpha = float(data.get('alpha', 0.5))
    beta0 = float(data.get('beta0', 1.0))
    gamma = float(data.get('gamma', 1.0))
    func_name = data.get('func_name', 'sphere') # Yeni parametre

    fa = FireflyAlgorithm(pop_size, max_iter, alpha, beta0, gamma, func_name)
    result = fa.run()

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
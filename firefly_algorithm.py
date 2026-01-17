import numpy as np

class FireflyAlgorithm:
    def __init__(self, pop_size=20, max_iter=50, alpha=0.5, beta0=1.0, gamma=1.0, func_name='sphere'):
        self.pop_size = pop_size
        self.max_iter = max_iter
        self.alpha = alpha
        self.beta0 = beta0
        self.gamma = gamma
        self.func_name = func_name
        
        # Fonksiyona göre sınırları belirle
        if self.func_name == 'rastrigin':
            self.lower_bound, self.upper_bound = -5.12, 5.12
        elif self.func_name == 'ackley':
            self.lower_bound, self.upper_bound = -5, 5
        else: # sphere
            self.lower_bound, self.upper_bound = -5, 5
        
    def objective_function(self, position):
        x, y = position[0], position[1]
        
        if self.func_name == 'rastrigin':
            return 20 + (x**2 - 10 * np.cos(2 * np.pi * x)) + (y**2 - 10 * np.cos(2 * np.pi * y))
        elif self.func_name == 'ackley':
            term1 = -20 * np.exp(-0.2 * np.sqrt(0.5 * (x**2 + y**2)))
            term2 = -np.exp(0.5 * (np.cos(2 * np.pi * x) + np.cos(2 * np.pi * y)))
            return term1 + term2 + np.e + 20
        else:
            return x**2 + y**2

    def run(self):
        fireflies = np.random.uniform(self.lower_bound, self.upper_bound, (self.pop_size, 2))
        light_intensity = np.array([self.objective_function(ind) for ind in fireflies])
        
        history = []
        convergence = []
        
        # --- DEĞİŞİKLİK BAŞLANGICI ---
        # İlk durumu kaydederken [x, y, z] formatında kaydediyoruz
        current_positions_with_z = []
        for i in range(self.pop_size):
            # Mevcut [x, y] konumuna z (ışık şiddeti) değerini ekle
            pos_z = fireflies[i].tolist() + [light_intensity[i]]
            current_positions_with_z.append(pos_z)
        history.append(current_positions_with_z)
        # --- DEĞİŞİKLİK SONU ---

        convergence.append(np.min(light_intensity))

        for t in range(self.max_iter):
            for i in range(self.pop_size):
                for j in range(self.pop_size):
                    if light_intensity[j] < light_intensity[i]:
                        r = np.linalg.norm(fireflies[i] - fireflies[j])
                        beta = self.beta0 * np.exp(-self.gamma * r**2)
                        random_step = self.alpha * (np.random.rand(2) - 0.5)
                        
                        fireflies[i] += beta * (fireflies[j] - fireflies[i]) + random_step
                        fireflies[i] = np.clip(fireflies[i], self.lower_bound, self.upper_bound)
                        light_intensity[i] = self.objective_function(fireflies[i])
            
            # --- DEĞİŞİKLİK BAŞLANGICI ---
            # Her iterasyonda yine [x, y, z] olarak kaydediyoruz
            current_positions_with_z = []
            for i in range(self.pop_size):
                pos_z = fireflies[i].tolist() + [light_intensity[i]]
                current_positions_with_z.append(pos_z)
            history.append(current_positions_with_z)
            # --- DEĞİŞİKLİK SONU ---

            convergence.append(np.min(light_intensity))
            
            # self.alpha *= 0.97 

        best_index = np.argmin(light_intensity)
        
        return {
            "history": history, # Artık her böcek [x, y, z] formatında
            "convergence": convergence,
            "best_solution": fireflies[best_index].tolist(),
            "best_value": light_intensity[best_index],
            "bounds": [self.lower_bound, self.upper_bound]
        }
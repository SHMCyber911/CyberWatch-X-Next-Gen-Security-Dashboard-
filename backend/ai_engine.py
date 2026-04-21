from sklearn.ensemble import IsolationForest

class AIEngine:
    def __init__(self):
        self.model = IsolationForest(contamination=0.2)

        # 🧠 تدريب مباشر (مهم جدًا)
        self.model.fit([[10], [20], [30], [40], [50], [60]])

    def predict(self, value):
        result = self.model.predict([[value]])

        return "ATTACK" if result[0] == -1 else "NORMAL"

import random, time, joblib

model = joblib.load('flood_model.pkl')

print("FloodGuard AI - Real-time Simulation Running...")
for i in range(5):
    rainfall = random.uniform(30, 250)
    river_level = random.uniform(1, 11)
    risk = model.predict([[rainfall, river_level]])[0]
    print(f'Rainfall: {rainfall:.1f} mm | River Level: {river_level:.2f} m --> Risk: {risk}')
    time.sleep(1)

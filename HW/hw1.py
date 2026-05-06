import numpy as np
import pandas as pd
import random
import seaborn as sns
import matplotlib.pyplot as plt

n_simulations = 5000
event_A = {1, 2}
theoretical_prob = 1/3
results = []
count_A = 0
relative_frequencies = []

# Simulation
for i in range(1, n_simulations + 1):
    die_roll = random.randint(1, 6)
    if die_roll in event_A:
        count_A += 1
    relative_frequencies.append(count_A / i)

df = pd.DataFrame({
    'Trial': range(1, n_simulations + 1),
    'Relative Frequency': relative_frequencies
})

# Visualization
sns.set_theme(style="whitegrid")
plt.figure(figsize=(12, 6))
plot = sns.lineplot(data=df, x='Trial', y='Relative Frequency', color='royalblue', linewidth=1)
plt.axhline(y=theoretical_prob, color='red', linestyle='--')

plt.title('Simulation of Relative Frequency of Event A = {1, 2}', fontsize=15)
plt.xlabel('Number of Experiments', fontsize=12)
plt.ylabel('Relative Frequency', fontsize=12)
plt.xlim(0, n_simulations)
plt.ylim(0, 0.4) 
plt.legend()
plt.show()
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def plot_loss(losses, percentile):
    mean_loss = losses.mean()
    VaR_value = np.percentile(losses, percentile)

    plt.figure(figsize=(10,6))
    
    #histogram with KDE
    sns.histplot(losses, bins=50, kde=True, color='skyblue', edgecolor='black', stat='density')
    
    #expected Loss line
    plt.axvline(mean_loss, color='green', linestyle='--', linewidth=2, label=f'Expected Loss: {mean_loss:.2f}')
    
    #VaR line
    plt.axvline(VaR_value, color='purple', linestyle='--', linewidth=2, label=f'VaR {percentile}%: {VaR_value:.2f}')
    
    plt.title("Portfolio Loss Distribution")
    plt.xlabel("Loss")
    plt.ylabel("Density")
    plt.legend()
    plt.grid(True)
    plt.show()
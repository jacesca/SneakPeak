import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import pearsonr


def corrfunc(x, y, **kws):
    (r, p) = pearsonr(x, y)
    return r ** 2


data = {'prop_tenure': [0.0, 0.0, 0.06, 0.38, 0.61, 0.01, 0.10, 0.04, 0.22],
        'prop_12m':    [0.0, 0.0, 0.06, 0.38, 0.61, 0.01, 0.10, 0.04, 0.22],
        'prop_6m':     [0.0, 0.0, 0.10, 0.25, 0.66, 0.02, 0.12, 0.04, 0.22]}
df = pd.DataFrame(data)

r_2 = corrfunc(df['prop_6m'], df['prop_tenure'])

g = sns.jointplot(x='prop_6m', y='prop_tenure', data=df, kind="reg")
g.ax_joint.text(s=f"r² = {r_2}",
                x=.05, y=.95, transform=g.ax_joint.transAxes,
                bbox={'boxstyle': 'round', 'pad': 0.25,
                      'facecolor': 'white', 'edgecolor': 'gray'})
plt.show()

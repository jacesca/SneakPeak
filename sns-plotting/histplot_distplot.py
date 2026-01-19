import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

data = {'prop_tenure': [0.0, 0.0, 0.06, 0.38, 0.61, 0.01, 0.10, 0.04, 0.22],
        'prop_12m':    [0.0, 0.0, 0.06, 0.38, 0.61, 0.01, 0.10, 0.04, 0.22],
        'prop_6m':     [0.0, 0.0, 0.10, 0.25, 0.66, 0.02, 0.12, 0.04, 0.22]}

df = pd.DataFrame(data)

# sns.distplot(sample_df, axlabel='BEDROOMS')
_ = sns.histplot(df['prop_6m'], kde=True, stat="density", linewidth=0)
plt.show()

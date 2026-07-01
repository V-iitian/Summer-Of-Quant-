from statsmodels.tsa.stattools import adfuller
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 

# url of the csv files containing data regarding a10 drug sales 
"""NON-STATIONARY SERIES"""
url = 'https://raw.githubusercontent.com/selva86/datasets/master/a10.csv'

#extracting dataframe from the csv files changes type of data columns as date and making it as index 
df = pd.read_csv(url ,parse_dates = ['date'],index_col='date')
# extracting out the values of sales in the series 
series = df.loc[:,'value'].values
#plotting the series using the pandas inbuilt plotting functions 
df.plot(figsize=(14,8),legend=None,title='a10-Drug Sales Series')
#plt.show()  #it will show you the series 

""" ### Some Discription related to ADFuller test ###
The packages and the data is loaded, we have everything needed to perform the test using adfuller().

An optional argument the adfuller() accepts is the number of lags you want to consider while performing the OLS regression.

By default, this value is 12*(nobs/100)^{1/4}, where nobs is the number of observations in the series. 
But, optionally you can specify either the maximum number of lags with maxlags parameter 
or let the algorithm compute the optimal number iteratively.

This can be done by setting the autolag='AIC'.
 By doing so, the adfuller will choose a the number of lags that yields the lowest AIC. 
 This is usually a good option to follow
"""
# performing the ADFuller test on our series with autolag ON

def ADFuller(series:pd.DataFrame):
    result = adfuller(series,autolag='AIC')


    """ ### I was Unaware of this ###
    By simply placing an f or F right before the opening quotation mark, 
    you tell Python: "Look inside this string, and if you see any curly braces {}, 
    evaluate whatever is inside them as Python code and print the result."
    """
    print(f'ADF Statistics: {result[0]}')
    print(f'n_lags: {result[2]}')
    print(f'p-value: {result[1]}')

    for key,value in result[4].items():
        print('Critical Value:')
        print(f' {key},{value}')
#NON-Stationary
#ADFuller(series)


#Stationary
series = np.random.randn(100)
ADFuller(series)

fig, axes = plt.subplots(figsize=(10,7))
plt.plot(series);
plt.title('Random');
plt.show()
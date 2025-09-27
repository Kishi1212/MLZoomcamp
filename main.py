# Question 1. Pandas version:
import pandas as pd
pd.__version__
# Output:
# 2.3.2

# Question 2. Records count:
import pandas as pd
data = "car_fuel_efficiency.csv"
df = pd.read_csv(data)
print(df)
# Output:
#       engine_displacement  num_cylinders  horsepower  vehicle_weight  ...  fuel_type         drivetrain num_doors fuel_efficiency_mpg
# 0                     170            3.0       159.0     3413.433759  ...   Gasoline    All-wheel drive       0.0           13.231729      
# 1                     130            5.0        97.0     3149.664934  ...   Gasoline  Front-wheel drive       0.0           13.688217      
# 2                     170            NaN        78.0     3079.038997  ...   Gasoline  Front-wheel drive       0.0           14.246341      
# 3                     220            4.0         NaN     2542.392402  ...     Diesel    All-wheel drive       2.0           16.912736      
# 4                     210            1.0       140.0     3460.870990  ...   Gasoline    All-wheel drive       2.0           12.488369      
# ...                   ...            ...         ...             ...  ...        ...                ...       ...                 ...      
# 9699                  140            5.0       164.0     2981.107371  ...     Diesel  Front-wheel drive       NaN           15.101802      
# 9700                  180            NaN       154.0     2439.525729  ...   Gasoline    All-wheel drive       0.0           17.962326      
# 9701                  220            2.0       138.0     2583.471318  ...     Diesel    All-wheel drive      -1.0           17.186587      
# 9702                  230            4.0       177.0     2905.527390  ...     Diesel  Front-wheel drive       1.0           15.331551      
# 9703                  270            3.0       140.0     2908.043477  ...     Diesel    All-wheel drive      -1.0           14.884467      
# [9704 rows x 11 columns]

# Question 3. Fuel types:
import pandas as pd
data = "car_fuel_efficiency.csv"
df = pd.read_csv(data)
print(df["fuel_type"].unique())
# Output:
# ['Gasoline' 'Diesel']

# Question 4. Missing values:
import pandas as pd
data = "car_fuel_efficiency.csv"
df = pd.read_csv(data)
print(df.isnull().sum())
# Output:
# engine_displacement      0
# num_cylinders          482
# horsepower             708
# vehicle_weight           0
# acceleration           930
# model_year               0
# origin                   0
# fuel_type                0
# drivetrain               0
# num_doors              502
# fuel_efficiency_mpg      0
# dtype: int64
### my comments: Multiple "cells" have missing values, accros 4 columns. Thus I answer "4".

# Question 5. Max fuel efficiency:
import pandas as pd
data = "car_fuel_efficiency.csv"
df = pd.read_csv(data)
print(df["fuel_efficiency_mpg"].max())
# Output:
# 25.96722204888372
### my comments: I don't see 25.xxx in the multiple choices, so I chose the option closest to that value. 

# Question 6. Median value of horsepower:
import pandas as pd
data = "car_fuel_efficiency.csv"
df = pd.read_csv(data)
print(df["horsepower"].median())
# Output:
# 149.0
### my comments: The multiple choices are between "Yes, it increased", "Yes, it decreased", and "No". I don't understand, so I answered "no"

# Q7:
import pandas as pd
data = "car_fuel_efficiency.csv"
df = pd.read_csv(data)
print(df["vehicle_weight"].sum())
# Output:
# 29124430.759692907
### my comments: The highest number in the multiple choices is 51. I answered that although I think it should be the above value















# # import numpy as np
# # import pandas as pd
# # import matplotlib.pyplot as plt
# # import seaborn as sns

# # df = pd.read_csv(r"D:\\Python_PROGRAM_Files\\Sales Prediction using Python\\Advertising.csv")
# # df.head()

# # df.shape    


# # df.describe()


# # sns.pairplot(df, x_vars=['TV', 'Radio','Newspaper'], y_vars='Sales', kind='scatter')
# # plt.show()

# # df['TV'].plot.hist(bins=10)


# # df['Radio'].plot.hist(bins=10, color="green", xlabel="Radio")


# # df['Newspaper'].plot.hist(bins=10,color="purple", xlabel="newspaper")


# # sns.heatmap(df.corr(),annot = True)
# # plt.show()


# # from sklearn.model_selection import train_test_split
# # X_train, X_test, y_train, y_test = train_test_split(df[['TV']], df[['Sales']], test_size = 0.3,random_state=0)


# # print(X_train)

# # print(y_train)


# # print(X_test)

# # print(y_test)


# # from sklearn.linear_model import LinearRegression
# # model = LinearRegression()
# # model.fit(X_train,y_train)


# # res= model.predict(X_test)
# # print(res)

# # model.coef_


# # model.intercept_


# # 0.05473199* 69.2 + 7.14382225


# # plt.plot(res)


# # plt.scatter(X_test, y_test)
# # plt.plot(X_test, 7.14382225 + 0.05473199 * X_test, 'r')
# # plt.show()


# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns

# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# # 1) Load
# df = pd.read_csv(r"D:\Python_PROGRAM_Files\Sales Prediction using Python\Advertising.csv")
# print(df.head())
# print("shape:", df.shape)
# print(df.describe())

# # 2) Quick visuals
# sns.pairplot(df, x_vars=['TV', 'Radio', 'Newspaper'], y_vars='Sales', kind='scatter')
# plt.suptitle("Sales vs Advertising spend (pairwise)", y=1.02)
# plt.show()

# fig, axes = plt.subplots(1, 3, figsize=(12,4))
# df['TV'].plot.hist(bins=10, ax=axes[0], title='TV')
# df['Radio'].plot.hist(bins=10, ax=axes[1], title='Radio')
# df['Newspaper'].plot.hist(bins=10, ax=axes[2], title='Newspaper')
# plt.tight_layout()
# plt.show()

# plt.figure(figsize=(6,5))
# sns.heatmap(df.corr(), annot=True, fmt=".2f", cmap="Blues")
# plt.title("Correlation matrix")
# plt.show()

# # 3) Train/test split (single feature TV)
# X = df[['TV']]
# y = df['Sales']
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=0)

# # 4) Fit Linear Regression
# model = LinearRegression()
# model.fit(X_train, y_train)

# coef = model.coef_[0]        # slope
# intercept = model.intercept_ # intercept
# print(f"Coefficient (slope) for TV: {coef:.6f}")
# print(f"Intercept: {intercept:.6f}")

# # 5) Predict & evaluate
# y_pred = model.predict(X_test)
# mae = mean_absolute_error(y_test, y_pred)
# mse = mean_squared_error(y_test, y_pred)
# rmse = np.sqrt(mse)
# r2 = r2_score(y_test, y_pred)

# print(f"MAE: {mae:.4f}, MSE: {mse:.4f}, RMSE: {rmse:.4f}, R^2: {r2:.4f}")

# # 6) Compare actual vs predicted (plot)
# plt.figure(figsize=(8,6))
# plt.scatter(X_test, y_test, label='Actual', alpha=0.7)
# # sort for a clean line
# sort_idx = np.argsort(X_test.values[:,0])
# X_test_sorted = X_test.values[:,0][sort_idx]
# y_pred_sorted = y_pred[sort_idx]
# plt.plot(X_test_sorted, y_pred_sorted, color='red', linewidth=2, label='Regression line')
# plt.xlabel('TV')
# plt.ylabel('Sales')
# plt.legend()
# plt.title('Sales vs TV spend (test set)')
# plt.show()

# # 7) Residual plot
# residuals = y_test - y_pred
# plt.figure(figsize=(7,5))
# plt.scatter(y_pred, residuals, alpha=0.7)
# plt.axhline(0, linestyle='--')
# plt.xlabel('Predicted Sales')
# plt.ylabel('Residuals (Actual - Predicted)')
# plt.title('Residual plot')
# plt.show()

# # 8) Predict for a single TV value (example you had: 69.2)
# tv_val = 69.2
# pred_single = intercept + coef * tv_val
# print(f"Predicted Sales for TV={tv_val}: {pred_single:.4f}")
# # Or using model.predict:
# print("Same via model.predict:", model.predict([[tv_val]])[0])




def sumOfFirstAndLast( nums):
    # add=0
    # for i in range(len(nums)):
    #     add=nums[0]+nums[-1]
    # print(add)
    add=nums[0]+nums[-1]
    print(add)

nums = [2, 3, 4, 5, 6]
sumOfFirstAndLast(nums)
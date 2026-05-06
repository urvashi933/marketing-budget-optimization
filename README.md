# Marketing Budget Optimization using Linear Regression

## 1. Project Overview & Business Problem
**Business Problem**: A company allocates its marketing budget across various channels: TV, Radio, Social Media, Search Ads, and Influencer marketing. The leadership team needs to understand which of these channels yields the highest return on investment (ROI) and how future budgets should be distributed to maximize total sales revenue.

**Why optimization is important**: Marketing budgets are finite. Over-investing in an underperforming channel or under-investing in a high-performing one leads to suboptimal sales. Optimization ensures that every dollar spent generates the maximum possible revenue.

**Prediction Goal**: The company wants to predict **Sales Revenue** based on the amount of money spent across different marketing channels.

**Variables**:
- **Independent Variables (Features)**: TV Spend, Radio Spend, Social Media Spend, Search Ads Spend, Influencer Spend.
- **Dependent Variable (Target)**: Sales Revenue.

**Why Regression?**: This is a regression problem because the target variable (Sales Revenue) is a continuous numerical value. Multiple Linear Regression is ideal here as it allows us to quantify the exact linear relationship between each independent marketing channel and the dependent sales revenue.

**Business Decision-Making**: Regression provides coefficients that act as direct multipliers. If we know that $1 in Radio generates $3.4 in Sales, while $1 in Influencers only generates $0.2 in Sales, we can confidently shift budget from Influencers to Radio to boost overall revenue without increasing the total marketing budget.

---

## 2. Dataset Description
The dataset contains 420 records of monthly marketing campaigns across different regions.
- **CampaignID**: Unique identifier.
- **Month / Region**: Temporal and spatial data.
- **TV_Spend**: Spend on TV advertising.
- **Radio_Spend**: Spend on Radio advertising.
- **SocialMedia_Spend**: Spend on Social Media advertising.
- **SearchAds_Spend**: Spend on Search Engine Ads.
- **Influencer_Spend**: Spend on Influencer Marketing.
- **Sales_Revenue**: Total generated sales revenue.

*(See `dataset_source.md` for full details.)*

---

## 3. Data Cleaning Summary
- **Dataset Overview & Summary Statistics**: The dataset consists of 420 rows and 9 columns. The average monthly sales revenue across all campaigns is ~$416k, with a standard deviation of $55k. The spend across channels varies, with TV having the highest variance.
- **Missing Values**: Found 4 missing values in `SocialMedia_Spend`. These were imputed using the median value to preserve data integrity without skewing the distribution.
- **Duplicates**: Checked for duplicate rows; none were found.
- **Data Types**: Verified that spend columns and sales revenue are numeric (`float64`), while Campaign ID, Month, and Region remain objects.
- **Outliers**: Identified outliers using the Interquartile Range (IQR) method. Some extreme values were observed in TV Spend (6) and Influencer Spend (4), but were kept as they represent legitimate high-budget campaigns rather than errors.

**Data Quality Assessment Before Modeling**:
The overall quality of the dataset is excellent. With missing values effectively imputed, zero duplicates, correct variable types, and outliers assessed as valid business data, the dataset is clean, robust, and perfectly primed for training an accurate multiple linear regression model without any distortion.

---

## 4. Exploratory Data Analysis (EDA) Insights
Visualizations for the following analyses are saved in the `images/` directory.

- **Distribution of Sales or Revenue**: 
  - *Interpretation*: The `sales_distribution.png` shows that `Sales_Revenue` is roughly normally distributed, peaking symmetrically around the average of $420k. This indicates a healthy, stable sales environment without extreme positive or negative skews.
- **Distribution of Each Marketing Spend Channel**:
  - *Interpretation*: The `spend_distributions.png` shows that the budgets allocated to TV, Radio, and Social Media are relatively evenly distributed across campaigns. TV Spend has the widest range, while Influencer Spend is typically clustered at lower amounts.
- **Scatter Plot of Each Channel vs Sales**:
  - *Interpretation*: The `scatter_channel_vs_sales.png` plots reveal a strong, visible positive linear relationship between `Radio_Spend` and `Sales_Revenue`. `SearchAds_Spend` also shows a distinct upward trend with sales. Conversely, `Influencer_Spend` appears heavily scattered with no clear trend line, indicating a weak relationship.
- **Correlation Heatmap**:
  - *Interpretation*: The `correlation_heatmap.png` quantifies the scatter plot visuals. `Radio_Spend` has the highest positive correlation with `Sales_Revenue`. `SearchAds_Spend` and `TV_Spend` also show moderate to strong positive correlations. `Influencer_Spend` shows the lowest correlation near zero.

**Channel-Wise Impact Discussion**:
Based on the visual EDA, Radio and Search Ads appear to be the primary drivers of sales. When spending increases in these two channels, sales revenue reliably scales upwards. TV provides a moderate, reliable impact. Social Media provides minimal impact. Influencer marketing shows virtually no predictable impact on sales, as high influencer spend campaigns frequently yield the same sales as low influencer spend campaigns.

*(Visualizations are available in the `images/` directory.)*

---

## 5. Regression Model Summary
We built a **Multiple Linear Regression** model using `scikit-learn`.
- **Inputs**: TV_Spend, Radio_Spend, SocialMedia_Spend, SearchAds_Spend, Influencer_Spend.
- **Output**: Sales_Revenue.
- **Data Split**: The dataset was split into 80% training data (to train the model) and 20% testing data (to evaluate the model on unseen data).

---

## 6. Model Evaluation Results
The model was evaluated on the 20% test set using standard regression metrics:
- **Mean Absolute Error (MAE): 19.87**
  - On average, our model's revenue predictions are off by about $19.87k.
- **Mean Squared Error (MSE): 912.98**
  - Penalizes larger errors more heavily.
- **Root Mean Squared Error (RMSE): 30.22**
  - The standard deviation of the prediction errors is roughly $30.22k.
- **R² Score: 0.8591 (85.91%)**
  - **Business Meaning**: 85.91% of the variance in Sales Revenue can be explained by our marketing spend data. This is a strong model, indicating that our marketing channels are highly predictive of sales.

---

## 7. Coefficient Interpretation & ROI Analysis
The model generated the following coefficients, which serve as a proxy for the **Return on Ad Spend (ROAS)** for each channel:

1. **Radio_Spend**: `3.41`
2. **SearchAds_Spend**: `2.67`
3. **TV_Spend**: `1.45`
4. **SocialMedia_Spend**: `0.70`
5. **Influencer_Spend**: `0.20`

**Channel Efficiency and Relative Impact**:
- **Radio** and **Search Ads** are the **most efficient** channels. Based on the model coefficients, they have the highest relative impact. For every additional $1,000 spent on Radio, Sales Revenue increases by **$3,410** (a 3.41x ROAS). For Search Ads, every $1,000 generates **$2,670** (a 2.67x ROAS).
- **TV Spend** operates at a moderate, positive efficiency, returning **$1,450** per $1,000 spent (1.45x ROAS).
- **Social Media** and **Influencers** are the **least efficient** channels. Social Media returns only **$700** for every $1,000 spent (0.70x ROAS), meaning it actively loses money on a gross revenue basis. Influencer Spend is the absolute weakest, bringing in a dismal **$200** for every $1,000 spent (0.20x ROAS). 

**Interpretation Summary**: 
Channels with coefficients greater than 1.0 generate positive gross revenue returns, while those below 1.0 (Social Media, Influencers) are highly inefficient and cannibalize the marketing budget.

---

## 8. Budget Recommendation
Based on the regression analysis and coefficient weights, we recommend the following strategic budget adjustments:

1. **Increase Budget For**:
   - **Radio**: This is the top-performing channel. Reallocate funds here to maximize overall revenue.
   - **Search Ads**: The second most effective channel. Continuing to scale search ads will yield highly predictable and profitable returns.
2. **Decrease Budget For**:
   - **Influencers**: This channel is highly ineffective based on the data. It has the lowest correlation to sales and the lowest model coefficient.
3. **Ineffective Channels**:
   - **Influencer Spend** appears largely ineffective. Unless it serves an unmeasured top-of-funnel brand awareness goal, direct-response budget should be pulled from this channel.
   - **Social Media Spend** (0.70) is also underperforming relative to its cost, returning less than $1 in revenue for every $1 spent.
4. **Risks to Consider**:
   - **Saturation/Diminishing Returns**: Linear regression assumes a straight line forever. In reality, scaling Radio spend 10x might saturate the audience and lower the ROI. Incremental scaling is advised.
   - **Attribution Overlap**: Customers might hear a Radio ad but click a Search Ad to buy. Reducing Social or Influencer spend might indirectly hurt Search Ad performance if those channels are assisting the final conversion.
5. **Additional Data Needed**:
   - Customer acquisition cost (CAC) per channel.
   - Profit margins (to calculate true net ROI, not just gross revenue).
   - Time-series or attribution window data to see how channels interact over time.

---

## 9. How to Run the Project
1. Clone this repository to your local machine.
2. Ensure you have Python installed.
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the main analysis script:
   ```bash
   python main.py
   ```
5. The script will output cleaning logs, model evaluation metrics, and coefficient values to the console.
6. Check the `images/` folder for generated EDA plots and the `outputs/` folder for the cleaned dataset and saved model.
# 📈 Part 4: Marketing Budget Optimization System

<p align="center">
  <a href="#project-title"><b>Project Title</b></a> •
  <a href="#business-problem"><b>Business Problem</b></a> •
  <a href="#dataset-sources"><b>Sources</b></a> •
  <a href="#dataset-description"><b>Dataset</b></a> •
  <a href="#tools-and-libraries"><b>Tools</b></a> •
  <a href="#steps-performed"><b>Pipeline</b></a> •
  <a href="#data-cleaning-summary"><b>Methodology</b></a> •
  <a href="#exploratory-data-analysis-eda-insights"><b>EDA Insights</b></a> •
  <a href="#model-evaluation-results"><b>Evaluation</b></a> •
  <a href="#coefficient-interpretation--roi-analysis"><b>ROI Analysis</b></a> •
  <a href="#budget-recommendation"><b>Recommendations</b></a> •
  <a href="#how-to-run-the-project"><b>Run Project</b></a>
</p>

---

## 📌 Navigation
- [Project Title](#project-title)
- [Business Problem](#business-problem)
- [Dataset Sources](#dataset-sources)
- [Dataset Description](#dataset-description)
- [Tools & Libraries](#tools-and-libraries)
- [Steps Performed](#steps-performed)
- [Data Cleaning Summary](#data-cleaning-summary)
- [Exploratory Data Analysis](#exploratory-data-analysis-eda-insights)
- [Regression Model Summary](#regression-model-summary)
- [Model Evaluation](#model-evaluation-results)
- [ROI Analysis](#coefficient-interpretation--roi-analysis)
- [Budget Recommendations](#budget-recommendation)
- [Execution Guide](#how-to-run-the-project)

## Project Title
Marketing Budget Optimization and ROI Prediction Analysis



## Business Problem
**Business Problem**: A company allocates its marketing budget across various channels: TV, Radio, Social Media, Search Ads, and Influencer marketing. The leadership team needs to understand which of these channels yields the highest return on investment (ROI) and how future budgets should be distributed to maximize total sales revenue.

**Why optimization is important**: Marketing budgets are finite. Over-investing in an underperforming channel or under-investing in a high-performing one leads to suboptimal sales. Optimization ensures that every dollar spent generates the maximum possible revenue.

**Prediction Goal**: The company wants to predict **Sales Revenue** based on the amount of money spent across different marketing channels.

**Variables**:
- **Independent Variables (Features)**: TV Spend, Radio Spend, Social Media Spend, Search Ads Spend, Influencer Spend.
- **Dependent Variable (Target)**: Sales Revenue.

**Why Regression?**: This is a regression problem because the target variable (Sales Revenue) is a continuous numerical value. Multiple Linear Regression is ideal here as it allows us to quantify the exact linear relationship between each independent marketing channel and the dependent sales revenue.

**Business Decision-Making**: Regression provides coefficients that act as direct multipliers. If we know that $1 in Radio generates $3.4 in Sales, while $1 in Influencers only generates $0.2 in Sales, we can confidently shift budget from Influencers to Radio to boost overall revenue without increasing the total marketing budget.

---

## Dataset Sources
The primary marketing dataset used for this analysis is sourced from the following repository:
- **Direct Link:** [Dataset Folder](https://drive.google.com/drive/folders/1XC-00liRViTlyeFaig3mYTkQcBrheph6?usp=sharing)
- **Primary File:** `part_4_marketing_budget_optimization.csv`

---

## Dataset Description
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

## 🛠️ Tools and Libraries
The following technological stack was utilized to build this budget optimization system:
- **Python (v3.8+):** The primary programming language for data analysis and modeling.
- **Pandas:** Used for data manipulation, imputation of missing values, and exploratory analysis.
- **NumPy:** Facilitated high-performance numerical computations.
- **Scikit-learn:** The core library used for building the **Multiple Linear Regression** model and calculating evaluation metrics.
- **Matplotlib & Seaborn:** Used for generating statistical visualizations, including correlation heatmaps and distribution plots.
- **Joblib:** Utilized for serializing and saving the trained model for future use.

---

## Steps Performed
The project was executed through a structured data science pipeline:
1. **Data Understanding & Loading:** Imported the raw marketing budget dataset and conducted an initial assessment of the variables and distribution.
2. **Data Cleaning:** Processed the dataset to handle missing values (median imputation), remove duplicates, and validate outliers in spend channels.
3. **Exploratory Data Analysis (EDA):** Performed statistical analysis and created visualizations (heatmaps, scatter plots) to identify correlations between spend and sales.
4. **Model Building:** Developed a **Multiple Linear Regression** model by splitting the data into training (80%) and testing (20%) sets.
5. **Model Evaluation:** Evaluated the model using MAE, RMSE, and R² scores to ensure predictive accuracy and reliability.
6. **Coefficient Interpretation:** Analyzed model coefficients to quantify the specific ROI (Return on Investment) for each marketing channel.
7. **Business Strategy Formulation:** Translated statistical insights into actionable budget recommendations for future marketing cycles.

---

## Data Cleaning Summary
- **Dataset Overview & Summary Statistics**: The dataset consists of 420 rows and 9 columns. The average monthly sales revenue across all campaigns is ~$416k, with a standard deviation of $55k. The spend across channels varies, with TV having the highest variance.
- **Missing Values**: Found 4 missing values in `SocialMedia_Spend`. These were imputed using the median value to preserve data integrity without skewing the distribution.
- **Duplicates**: Checked for duplicate rows; none were found.
- **Data Types**: Verified that spend columns and sales revenue are numeric (`float64`), while Campaign ID, Month, and Region remain objects.
- **Outliers**: Identified outliers using the Interquartile Range (IQR) method. Some extreme values were observed in TV Spend (6) and Influencer Spend (4), but were kept as they represent legitimate high-budget campaigns rather than errors.

**Data Quality Assessment Before Modeling**:
The overall quality of the dataset is excellent. With missing values effectively imputed, zero duplicates, correct variable types, and outliers assessed as valid business data, the dataset is clean, robust, and perfectly primed for training an accurate multiple linear regression model without any distortion.

---

## Exploratory Data Analysis (EDA) Insights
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

## Regression Model Summary
We built a **Multiple Linear Regression** model using `scikit-learn`.
- **Inputs**: TV_Spend, Radio_Spend, SocialMedia_Spend, SearchAds_Spend, Influencer_Spend.
- **Output**: Sales_Revenue.
- **Data Split**: The dataset was split into 80% training data (to train the model) and 20% testing data (to evaluate the model on unseen data).

---

## Model Evaluation Results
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

## Coefficient Interpretation & ROI Analysis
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

## Budget Recommendation
From a Business Analyst perspective, the objective is to optimize the marketing mix to maximize total Sales Revenue without necessarily increasing the total marketing budget. Based on our regression coefficients, here are the strategic recommendations:

### 1. Channels That Should Receive MORE Budget
- **Radio Spend**
  - **Analysis**: Radio is the highest performing asset in the portfolio, returning $3.41 for every $1.00 spent.
  - **Recommended Action**: Shift 20-30% of the budget currently allocated to underperforming channels directly into Radio, monitoring closely for audience saturation.
- **Search Ads Spend**
  - **Analysis**: Search Ads act as a strong secondary driver of intent-based purchases, returning $2.67 per $1.00 spent.
  - **Recommended Action**: Incrementally scale the Search Ads budget by 10-15% next quarter.

### 2. Channels That Should Receive LESS Budget (Ineffective Channels)
- **Influencer Spend**
  - **Analysis**: Influencer marketing is definitively the most ineffective channel. It returns only $0.20 per $1.00 spent, actively destroying ROI.
  - **Recommended Action**: Eliminate or drastically reduce Influencer spend (cut by 80%+). Only retain influencers if they are strictly tied to performance-based affiliate payouts rather than upfront fees.
- **Social Media Spend**
  - **Analysis**: Social Media returns $0.70 per $1.00 spent, operating at a gross loss.
  - **Recommended Action**: Decrease Social Media budget by 30-40%. 

### 3. Business Risks to Consider Before Changing Budgets
- **Analysis**: The regression model assumes linear growth, but marketing channels experience diminishing returns. Furthermore, the model does not account for multi-touch attribution (e.g., a customer might discover the brand via an Influencer but convert via a Search Ad).
- **Recommended Action**: Do not reduce Social/Influencer budgets to absolute zero immediately. Instead, phase the budget shift over a 3-month period while closely monitoring Search Ad conversion rates to ensure there is no hidden dependency.

### 4. Additional Data Needed to Improve Analysis
- **Analysis**: Gross revenue coefficients do not tell the whole story of true profitability.
- **Recommended Action**: To provide a fully accurate net-ROI model in the future, the data engineering team should provide:
  - Profit margins (Cost of Goods Sold).
  - Time-series data (to measure long-term customer lifetime value vs. immediate campaign sales).
  - Multi-touch attribution data to track the full customer journey.

---

## How to Run the Project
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
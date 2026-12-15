# ☕ BeanAtlas | From Farm to Cup

An interactive coffee quality analytics dashboard exploring the geography, growing conditions, processing techniques, and sensory characteristics associated with coffee quality.

**What makes an exceptional cup of coffee?**

**Live Application:** [Explore BeanAtlas](https://beanatlas.onrender.com)

> Hosted on Render's free tier. The application may take
> longer to load after a period of inactivity.

---

## Project Overview

BeanAtlas transforms historical Coffee Quality Institute (CQI) assessments into an interactive analytical experience. The application enables users to explore coffee quality through geographical comparisons, statistical relationships, and sensory profiles.

The dashboard contains 1,338 cleaned coffee observations across 36 known origin categories.

## Dashboard Features

### 🌍 Global Origins

- Interactive geographical choropleth map
- Sample count, average score, and median score views
- Country-specific quality and altitude statistics
- Interactive origin selection
- Origin rankings with adjustable minimum sample thresholds

### 🔬 Science of Quality

- Altitude versus cup score scatter plot
- Spearman correlation analysis
- Optional linear trend line
- Processing method box plots
- Descriptive statistics by processing method
- Arabica and Robusta distribution comparisons
- Percentage and sample count histogram modes

### ☕ Sensory Explorer

- Interactive radar chart comparing coffee origins
- Sensory attribute comparison table
- Pearson and Spearman correlation heatmaps
- Adjustable higher-scoring coffee threshold
- Comparative sensory attribute analysis

## Interactive Controls

Users can filter the dashboard by:

- Country of origin
- Processing method
- Coffee species
- Total cup score range

Additional visualization-specific controls support more detailed exploration.

## Key Findings

- Coffee quality varies across geographical origins, although sample coverage differs considerably.
- Growing altitude exhibits a weak positive association with total cup score.
- Processing methods and coffee species have overlapping quality distributions.
- Flavor and aftertaste demonstrate a strong positive association.
- Coffee quality is multidimensional and cannot be adequately represented by a single characteristic.

## Dataset

The dataset originates from the Coffee Quality Institute (CQI) and was distributed through the TidyTuesday project in July 2020.

**Source:** [TidyTuesday - Coffee Ratings](https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-07-07)

The cleaned dataset is stored in a private Amazon S3 bucket and retrieved at application runtime.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and application logic |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical calculations |
| Plotly | Interactive visualizations |
| AWS S3 | Cloud dataset storage |
| AWS IAM | Restricted dataset access |
| Boto3 | AWS integration |
| Render | Cloud application hosting |
| GitHub | Version control and documentation |

## Application Architecture

```mermaid
flowchart LR
    A[Private AWS S3 Bucket] --> B[Authenticated Boto3 Request]
    B --> C[Streamlit Data Cache]
    C --> D[Data Processing]
    D --> E[Interactive Plotly Visualizations]
    E --> F[Public Web Application]
```

## Security and Data Management

- The S3 bucket blocks public access.
- A dedicated IAM user has read-only access to the required dataset.
- AWS credentials are managed through environment variables.
- Credentials and local CSV files are excluded from version control.
- Streamlit caches the retrieved dataset for one hour to reduce repeated S3 requests.

## Running Locally

Python 3.13 is recommended.

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Configure valid AWS credentials through environment variables:

- AWS_ACCESS_KEY_ID
- AWS_SECRET_ACCESS_KEY
- AWS_DEFAULT_REGION

The application requires authorized read access to its configured S3 object.

Start the application:

```bash
python -m streamlit run app.py
```

## Data Limitations

- Historical assessments do not represent current global coffee production.
- Sample sizes differ across countries, processing methods, and species.
- Missing or implausible altitude observations are excluded from altitude-specific analysis.
- Arabica and Robusta may be assessed using different grading criteria.
- Sensory attributes contribute to total cup scores.
- Observed statistical associations do not establish causation.

## AI Acknowledgement

OpenAI's ChatGPT(6.2) was used to assist with coding assistance, debugging, CSS styling,and troubleshooting in deployment. All AI-assisted outputs were reviewed and tested by the author, who takes responsibility for the final implementation and analysis.

## Author

**Snehdeep Kaur**

MS in Data Analytics Engineering  
Northeastern University — Vancouver

IE 6600 | Fall 2026

---

*BeanAtlas — Understanding coffee quality, from farm to cup.*

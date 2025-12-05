# Cholesterol Distribution Analysis

A Python data analysis project that examines total cholesterol levels in US males aged 40-60 using NHANES (National Health and Nutrition Examination Survey) data.

## 📊 Project Overview

This project analyzes cholesterol distribution data from the NHANES 2021-2022 survey, focusing on males aged 40-60. It processes raw survey data, creates statistical distributions, and generates visualizations to understand cholesterol level patterns in this demographic.

## 🚀 Features

- **Data Processing**: Converts and processes NHANES XPT files to CSV format
- **Statistical Analysis**: Creates detailed cholesterol level distributions (50-400 mg/dL range)
- **Visualization**: Generates publication-quality charts showing cholesterol distribution patterns
- **Demographic Filtering**: Focuses on specific demographic groups (males 40-60 years old)
- **Export Capabilities**: Outputs both raw data and processed distributions

## 📁 Project Structure

```
├── cholesterol.py          # Main analysis script
├── convert.py              # Data conversion utilities
├── DEMO_L.xpt             # NHANES demographic data (raw)
├── TCHOL_L.xpt            # NHANES cholesterol data (raw)
├── demo.csv               # Processed demographic data
├── tchol.csv              # Processed cholesterol data
├── distribution.csv       # Final cholesterol distribution
├── cholesterol_distribution_males_40_60.png  # Output visualization
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7+
- pip package manager

### Dependencies
```bash
pip install pandas numpy matplotlib pyreadstat
```

### Quick Start
1. Clone or download the project files
2. Ensure NHANES data files are present (DEMO_L.xpt, TCHOL_L.xpt)
3. Run the analysis:
   ```bash
   python cholesterol.py
   ```

## 📈 Analysis Details

### Data Source
- **NHANES 2021-2022**: National Health and Nutrition Examination Survey
- **Demographic**: Males aged 40-60 years
- **Sample Size**: 2,960+ individuals (filtered from larger dataset)

### Methodology
1. **Data Loading**: Reads XPT files using pyreadstat
2. **Data Cleaning**: Filters for target demographic (males 40-60)
3. **Distribution Analysis**: Creates 70-bin histogram (50-400 mg/dL, 5 mg/dL steps)
4. **Visualization**: Generates bar chart with key statistical markers
5. **Export**: Saves distribution data and visualization

### Key Findings
- Mean total cholesterol: ~184 mg/dL (population average)
- Distribution shows typical bell-curve pattern
- Includes statistical markers at clinically relevant levels

## 📊 Output Files

### distribution.csv
Contains 70 rows of cholesterol distribution data:
- `cholesterol_level`: Cholesterol values (50-400 mg/dL)
- `population_perc`: Percentage of population at each level

### Visualization
- `cholesterol_distribution_males_40_60.png`: High-resolution chart showing:
  - Bar chart of cholesterol distribution
  - Population percentages
  - Key statistical markers
  - Professional styling for publications

## 🔧 Usage Examples

### Basic Analysis
```python
python cholesterol.py
```
This will:
- Process raw NHANES data
- Generate distribution analysis
- Create visualization
- Export results to CSV and PNG

### Data Conversion Only
```python
python convert.py
```
Converts XPT files to CSV format for further analysis.

## 📋 Requirements

### System Requirements
- Windows/Linux/macOS
- 4GB RAM minimum
- 100MB storage space

### Python Dependencies
- `pandas>=1.0.0` - Data manipulation and analysis
- `numpy>=1.18.0` - Numerical operations
- `matplotlib>=3.1.0` - Data visualization
- `pyreadstat>=1.0.0` - Reading SAS XPT files

## 📖 Data Dictionary

### Input Data (NHANES)
- **SEQN**: Respondent sequence number
- **RIAGENDR**: Gender (1 = Male, 2 = Female)
- **RIDAGEYR**: Age in years
- **LBXTC**: Total cholesterol (mg/dL)

### Output Data
- **cholesterol_level**: Binned cholesterol values
- **population_perc**: Population percentage for each bin

## 🎯 Clinical Relevance

The analysis focuses on clinically relevant cholesterol ranges:
- **Normal**: < 200 mg/dL
- **Borderline High**: 200-239 mg/dL
- **High**: ≥ 240 mg/dL

The visualization highlights the 184 mg/dL marker, which represents the population mean for this demographic.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your modifications
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source. Please ensure proper citation if using in research or publications.

## ⚠️ Important Notes

- **Data Privacy**: This project uses publicly available NHANES data
- **Research Use**: Results should be validated with current medical guidelines
- **Data Updates**: NHANES releases new data periodically - update files accordingly

## 📞 Support

For questions about:
- **Data Analysis**: Check the methodology in `cholesterol.py`
- **Technical Issues**: Review dependency versions and system requirements
- **Research Applications**: Consult medical professionals for clinical interpretations

---

**Generated Results**: The current analysis shows a mean cholesterol level of 184 mg/dL for US males aged 40-60, based on NHANES 2021-2022 data.

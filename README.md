# 📊 Pandas Analyzer & Data Visualization  

A Python-based **Sales Data Analysis and Visualization Tool** built with **Pandas** and **Matplotlib**.  
This project helps users load, clean, manipulate, and visualize sales data interactively via a **console-driven interface**.  

---

## 🚀 Features  

- **Dataset Handling**  
  - Load sales dataset from a CSV file.  
  - Explore data: preview rows, columns, types, and basic info.  
  - Handle missing values (fill, drop, or replace).  

- **Data Operations**  
  - Apply **aggregate functions** (sum, mean, count, etc.).  
  - Create **pivot tables** for summarization.  

- **Descriptive Statistics**  
  - Generate statistical insights (mean, std, percentiles).  

- **Visualization**  
  - Interactive chart selection:  
    - 📊 Bar Plot  
    - 📈 Line Plot  
    - 🥧 Pie Chart  
    - 📉 Histogram  
    - 🔵 Scatter Plot  
  - Save plots as images (`.png`, `.jpg`, etc.).  

- **Interactive Console Menu**  
  - Step-by-step navigation with numbered options.  
  - User-friendly prompts for column selections and choices.  

---

## 📂 Project Structure  

```
├── main.py              # Core Python script
├── sales_data.csv       # Sample dataset (user-provided)
├── README.md            # Documentation
├── screenshots/         # Preview images
```

---

## ⚙️ Installation  

1. Clone this repository or download the files.

```sh
git clone https://github.com/Prath-Digital/Python_PR.-9-Visualizer.git
```

2. Install dependencies:  

```bash
pip install pandas matplotlib
```

---

## ▶️ Usage  

Run the program:  

```bash
python main.py
```

You will see a menu like this:

```
Data Analysis & Visualization Program
1. Load dataset
2. Explore data
3. Perform DataFrame operations
4. Handle missing data
5. Generate Descriptive Statistics
6. Data Visualization
7. Save file
8. Exit
```

---

## 🖼️ Preview (Screenshots)  

### 🔹 Main Menu  
![Main Menu](./screenshots/main_menu.png)  

### 🔹 Exploring Data  
![Explore Data](./screenshots/explore_data.png)

### 🔹 Handling Missing Data  
![Handle Missing Data](./screenshots/handle_missing_data.png)  

### 🔹 Data Operations  
![Data Operations](./screenshots/data_operations.png)  

### 🔹 Data Visualization (Menu)  
![Visualization Menu](./screenshots/visualization_menu.png)  

### 🔹 Scatter Plot Example  
![Scatter Plot](./screenshots/scatter_plot.png)

### All in one GIF
![All in one GIF](./screenshots/all_in_one.gif)
---

## 📊 Example Dataset (sales_data.csv)  

| SalesID | Product   | Region   | Sales | Year |
|---------|----------|---------|-------|------|
| 101     | Product A | North   | 500   | 2022 |
| 102     | Product B | East    | 600   | 2022 |
| 103     | Product C | West    | 700   | 2022 |
| 104     | Product D | South   | 800   | 2022 |
| 105     | Product E | Central | 550   | 2022 |

---

## 🔮 Future Enhancements  

- Add **Seaborn** for advanced styled plots.  
- Implement **search & filter** operations (e.g., by region, product).  
- Add **object-oriented extensions** with inheritance and operator overloading.  
- Support **exporting reports** (CSV, Excel, PDF).  

---

## 📝 License  

This project is open-source and available under the **MIT License**.  

import matplotlib.pyplot as plt
import pandas as pd
class SalesDataAnalyzer:
    def __init__(self):
        self.data = None

    def load_dataset(self, file_path):
        try:
            self.data = pd.read_csv(file_path)
            print("Dataset loaded successfully!")
        except FileNotFoundError:
            print("File not found. Please check the file path.")
        except BaseException as e:
            print(f"An error occurred: {e}")

    def explore_data(self):
        if self.data is not None:
            print("Displaying the first 5 rows:")
            print(self.data.head())
            print("\nDisplaying the last 5 rows:")
            print(self.data.tail())
            print("\nColumn names:")
            print(self.data.columns.tolist())
            print("\nData types:")
            print(self.data.dtypes)
        else:
            print("No dataset loaded. Please load a dataset first.")

    def handle_missing_data(self):
        if self.data is not None:
            print("Handling missing values:")
            print(f"Missing values: {self.data.isnull().sum()}")
            choice = input("1. Fill missing values with mean\n2. Drop rows with missing values\n3. Replace with a specific value\nEnter your choice: ")
            if choice == '1':
                self.data.fillna(self.data.mean(), inplace=True)
                print("Missing values filled with mean.")
            elif choice == '2':
                self.data.dropna(inplace=True)
                print("Rows with missing values dropped.")
            elif choice == '3':
                value = input("Enter the value to replace missing data: ")
                self.data.fillna(value, inplace=True)
                print(f"Missing values replaced with {value}.")
            else:
                print("Invalid choice.")
        else:
            print("No dataset loaded. Please load a dataset first.")

    def perform_data_operations(self):
        if self.data is not None:
            print("Performing data operations:")
            choice = input("1. Aggregate functions (sum, mean, etc.)\n2. Create pivot table\nEnter your choice: ")
            if choice == '1':
                print(self.data.describe())
            elif choice == '2':
                index = input("Enter index column: ")
                columns = input("Enter columns: ")
                values = input("Enter values: ")
                print(self.data.pivot_table(index=index, columns=columns, values=values))
            else:
                print("Invalid choice.")
        else:
            print("No dataset loaded. Please load a dataset first.")

    def generate_descriptive_statistics(self):
        if self.data is not None:
            print("Descriptive Statistics:")
            print(self.data.describe())
        else:
            print("No dataset loaded. Please load a dataset first.")

    def data_visualization(self):
        if self.data is not None:
            print("Data Visualization:")
            choice = input("1. Bar Plot\n2. Line Plot\n3. Pie Chart\n4. Histogram\n5. Scatter Plot\nEnter your choice: ")
            if choice == '1':
                self.data.plot(kind='bar')
            elif choice == '2':
                self.data.plot(kind='line')
            elif choice == '3':
                self.data['Sales'].value_counts().plot(kind='pie')
            elif choice == '4':
                self.data['Sales'].plot(kind='hist')
            elif choice == '5':
                x_col = input("Enter x-axis column name: ")
                y_col = input("Enter y-axis column name: ")
                self.data.plot(kind='scatter', x=x_col, y=y_col)
            plt.show()
        else:
            print("No dataset loaded. Please load a dataset first.")

    def save_file(self):
                if self.data is not None:
                    print("What do you want to save?")
                    print("1. Save current plot")
                    print("2. Save improved data (CSV)")
                    choice = input("Enter your choice: ")
                    if choice == '1':
                        print("Which plot do you want to save?")
                        plot_choice = input("1. Bar Plot\n2. Line Plot\n3. Pie Chart\n4. Histogram\n5. Scatter Plot\nEnter your choice: ")
                        file_name = input("Enter file name to save the plot (e.g., plot.png): ")
                        try:
                            if plot_choice == '1':
                                self.data.plot(kind='bar')
                            elif plot_choice == '2':
                                self.data.plot(kind='line')
                            elif plot_choice == '3':
                                self.data['Sales'].value_counts().plot(kind='pie')
                            elif plot_choice == '4':
                                self.data['Sales'].plot(kind='hist')
                            elif plot_choice == '5':
                                x_col = input("Enter x-axis column name: ")
                                y_col = input("Enter y-axis column name: ")
                                self.data.plot(kind='scatter', x=x_col, y=y_col)
                            else:
                                print("Invalid plot choice.")
                                return
                            plt.savefig(file_name)
                            print(f"Plot saved as {file_name}")
                            plt.close()
                        except Exception as e:
                            print(f"Error saving plot: {e}")
                    elif choice == '2':
                        file_name = input("Enter file name to save the data (e.g., data.csv): ")
                        try:
                            self.data.to_csv(file_name, index=False)
                            print(f"Data saved as {file_name}")
                        except Exception as e:
                            print(f"Error saving data: {e}")
                    else:
                        print("Invalid choice.")
                else:
                    print("No dataset loaded. Please load a dataset first.")
def main():
    analyzer = SalesDataAnalyzer()
    while True:
        print("\nData Analysis & Visualization Program")
        print("1. Load dataset")
        print("2. Explore data")
        print("3. Perform DataFrame operations")
        print("4. Handle missing data")
        print("5. Generate Descriptive Statistics")
        print("6. Data Visualization")
        print("7. Save file")
        print("8. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            file_path = input("Enter the path of the dataset (CSV file): ")
            analyzer.load_dataset(file_path)
        elif choice == '2':
            analyzer.explore_data()
        elif choice == '3':
            analyzer.perform_data_operations()
        elif choice == '4':
            analyzer.handle_missing_data()
        elif choice == '5':
            analyzer.generate_descriptive_statistics()
        elif choice == '6':
            analyzer.data_visualization()
        elif choice == '7':
            analyzer.save_file()
        elif choice == '8':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
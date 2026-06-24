from data_familiarization import familiarize_data
from data_cleaning import clean_data
from data_extraction import extract_results
from eda_and_bi import run_eda_pipeline  # Task 2 Integration

def main():
    print("\n####################################################")
    print("     TASK 1: DATA IMMERSION AND WRANGLING")
    print("####################################################")
    familiarize_data("original_data.csv")
    clean_data(input_file="original_data.csv", output_file="cleaned_data.csv")
    extract_results(input_file="cleaned_data.csv", summary_file="extracted_summary.csv", mismatch_file="sales_mismatches.csv")

    print("\n####################################################")
    print("     TASK 2: EDA & BUSINESS INTELLIGENCE")
    print("####################################################")
    # Run the comprehensive descriptive and multivariate EDA tasks
    run_eda_pipeline("cleaned_data.csv")
    
    print("\n####################################################")
    print("     ALL REQUISITE PIPELINE WORKSHOPS COMPLETED")
    print("####################################################")

if __name__ == "__main__":
    main()

    
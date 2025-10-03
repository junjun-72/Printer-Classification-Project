# Forensic Classification of Laser Printer Brands

This repository contains the data and analysis code for the manuscript titled "Laser-Printed Document Classification Using Random Forest and Grey Prediction Models".

## Description

This study focuses on the classification of laser printer brands based on microscopic features extracted from printed documents. The code provided reproduces the classification results for different types of printed characters as described in the paper.

## Contents

The repository is structured as follows:

- `/the same markers`: Contains Excel data files for punctuation marks.
- `/the same number of strokes`: Contains Excel data files for Chinese characters with the same number of strokes (e.g., 3-stroke, 12-stroke).
- `/the same partials`: Contains Excel data files for Chinese characters with the same radicals (e.g., "口", "亻").
- `/the same word`: Contains Excel data files for the same Chinese character (e.g., "画").
- `analysis_code.py`: The Python script to perform Random Forest classification on a sample dataset (e.g., 12-stroke characters).

## Data Description

All data is stored in `.xlsx` format. Each file contains the extracted feature values for samples from different printer brands. The columns are:
- `打印机` (Printer): The brand of the printer, which serves as the label.
- `[Feature Name 1]`, `[Feature Name 2]`, ...: The numerical values for each extracted feature (e.g., Gray Average, Area, etc.).

## How to Use the Code

1.  **Prerequisites:**
    Ensure you have Python installed, along with the following libraries:
    - pandas
    - scikit-learn
    - numpy
    - python-docx
    You can install them using pip: `pip install pandas scikit-learn numpy python-docx`

2.  **Running the Analysis:**
    The provided script `analysis_code.py` is an example that runs the classification for the 12-stroke character dataset. To run it, navigate to the root directory (`Printer_Classification_Project/`) in your terminal and execute:
    ```bash
    python analysis_code.py
    ```
    The script will train the model, print the classification report to the console, and save a detailed report as a Word document named `12画分类报告.docx` in the root directory. To analyze other datasets, you can modify the `file_path` variable within the script.

## License

The data in this repository is made available under the **Creative Commons Attribution 4.0 (CC BY 4.0)** license.
The source code is made available under the **MIT License**.

## Contact

For any questions, please contact Yinxuan Qu at 20196852@ppsuc.edu.cn.

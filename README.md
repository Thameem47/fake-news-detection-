# Fake News Detection System

## Project Introduction

The Fake News Detection System is a Machine Learning project developed to identify whether a given news article is **Real or Fake**. It uses Natural Language Processing (NLP) techniques to examine the content of news articles and classify them based on patterns learned from previously labeled data.

The machine learning model was developed and trained using Google Colab, while Streamlit was used to create an interactive web application for users.

## Dataset Information

This project uses the **Fake and Real News Dataset** available on Kaggle, which contains approximately 45,000 news articles classified into two categories: Real and Fake.

During data preparation, the article title and its main content were combined into a single text input. This helps the model learn from more information and improves its ability to identify differences between genuine and misleading news.

## Tools and Technologies

The project was developed using the following technologies:

- **Python:** Main programming language.
- **Pandas:** Used for handling and preparing the dataset.
- **Scikit-learn:** Used for machine learning model development.
- **TF-IDF:** Converts news text into numerical features.
- **Logistic Regression:** Classifies articles as Real or Fake.
- **Streamlit:** Provides the interactive web interface.
- **Google Colab:** Used for training the machine learning model.

## Model Training and Accuracy

The dataset was divided into two parts:

- 80% of the data was used for training.
- 20% of the data was used for testing.

A Logistic Regression algorithm was selected because it is efficient for binary classification and works well with text-based data.

The trained model achieved an accuracy of **98.78%** on the test dataset.

## Project Files

The project folder contains four main files:

| File | Description |
|---|---|
| `app.py` | Contains the Streamlit application code. |
| `model.pkl` | Stores the trained Logistic Regression model. |
| `vectorizer.pkl` | Stores the TF-IDF vectorizer used to process text. |
| `README.md` | Provides project details and setup instructions. |

## Installation Requirements

Make sure Python is installed on your computer. Then open a terminal or command prompt and install the required packages:

```bash
pip install streamlit scikit-learn pandas
```

## Running the Project

Follow these steps to launch the application:

1. Open the terminal or command prompt.
2. Navigate to the directory containing the project files.
3. Execute the following command:

```bash
streamlit run app.py
```

4. Streamlit will launch the application in your default web browser.

## Using the Application

After launching the application:

1. Open the Fake News Detection dashboard.
2. Copy and paste the content of a news article into the provided text box, or enter your own text.
3. Click the **Authenticate Article** button.
4. The application processes the entered content using the trained machine learning model.
5. The result displays a prediction indicating whether the article is **Real or Fake**.

## Conclusion

This project demonstrates how Machine Learning and Natural Language Processing can be applied to a real-world problem. By combining TF-IDF text vectorization with Logistic Regression, the system provides a fast and interactive way to classify news articles based on their textual patterns.

The project also demonstrates the practical integration of a trained machine learning model with a Streamlit web application.
# This file stores all the course sections and lecture names

COURSE_SECTIONS=[
    {
        "id": 1,
        "section": "Python Fundamentals for ML",
        "lectures": [
            "Python Basics & Setup",
            "Data Types & Variables",
            "Control Flow",
            "Functions & OOP",
            "Libraries Overview (NumPy, Pandas)",
        ]
    },
    {
        "id": 2,
        "section": "Mathematics for Machine Learning",
        "lectures": [
            "Linear Algebra Basics",
            "Vectors & Matrices",
            "Calculus Intuition",
            "Probability & Statistics",
            "Hypothesis Testing",
        ]
    },
    {
        "id": 3,
        "section": "Data Preprocessing & EDA",
        "lectures": [
            "Pandas Deep Dive",
            "Data Cleaning Techniques",
            "Exploratory Data Analysis",
            "Feature Engineering",
            "Handling Missing Values",
            "Outlier Detection",
        ]
    },
    {
        "id": 4,
        "section": "Supervised Learning - Regression",
        "lectures": [
            "Linear Regression Theory",
            "Gradient Descent",
            "Regularization (Lasso/Ridge)",
            "Polynomial Regression",
            "End-to-End Regression Project",
        ]
    },
    {
        "id": 5,
        "section": "Supervised Learning - Classification",
        "lectures": [
            "Logistic Regression",
            "Decision Trees",
            "Random Forests",
            "SVM (Support Vector Machines)",
            "Naive Bayes",
            "K-Nearest Neighbors",
        ]
    },
    {
        "id": 6,
        "section": "Model Evaluation & Optimization",
        "lectures": [
            "Cross Validation",
            "Confusion Matrix & Metrics",
            "ROC & AUC Curves",
            "Hyperparameter Tuning",
            "GridSearchCV & RandomizedSearchCV",
        ]
    },
    {
        "id": 7,
        "section": "Unsupervised Learning",
        "lectures": [
            "K-Means Clustering",
            "Hierarchical Clustering",
            "DBSCAN",
            "PCA (Dimensionality Reduction)",
            "t-SNE Visualization",
        ]
    },
    {
        "id": 8,
        "section": "Ensemble Methods",
        "lectures": [
            "Bagging & Boosting Concepts",
            "AdaBoost",
            "Gradient Boosting",
            "XGBoost",
            "LightGBM",
            "CatBoost",
        ]
    },
    {
        "id": 9,
        "section": "Deep Learning Fundamentals",
        "lectures": [
            "Neural Network Architecture",
            "Activation Functions",
            "Backpropagation",
            "Optimizers (Adam, SGD, RMSProp)",
            "Loss Functions",
            "TensorFlow/Keras Intro",
        ]
    },
    {
        "id": 10,
        "section": "Convolutional Neural Networks",
        "lectures": [
            "CNN Architecture",
            "Filters & Pooling",
            "Transfer Learning",
            "VGG, ResNet, EfficientNet",
            "CNN Project - Image Classification",
        ]
    },
    {
        "id": 11,
        "section": "Recurrent Neural Networks (RNN)",
        "lectures": [
            "RNN Basics",
            "LSTM & GRU",
            "Sequence-to-Sequence Models",
            "Time Series with RNN",
            "End-to-End RNN Project",
        ]
    },
    {
        "id": 12,
        "section": "Natural Language Processing (NLP)",
        "lectures": [
            "Text Preprocessing",
            "Bag of Words & TF-IDF",
            "Word Embeddings (Word2Vec, GloVe)",
            "Sentiment Analysis",
            "Named Entity Recognition",
            "NLP Project",
        ]
    },
    {
        "id": 13,
        "section": "Transformers & Generative AI",
        "lectures": [
            "Attention Mechanism",
            "BERT & GPT Architecture",
            "HuggingFace Library",
            "Fine-tuning Transformers",
            "LLM Applications",
            "Generative AI Projects",
        ]
    },
    {
        "id": 14,
        "section": "MLOps Fundamentals",
        "lectures": [
            "MLOps Overview & Lifecycle",
            "Git & GitHub for ML",
            "DVC (Data Version Control)",
            "MLflow Experiment Tracking",
            "Model Registry",
            "CI/CD for ML",
        ]
    },
    {
        "id": 15,
        "section": "Model Deployment",
        "lectures": [
            "Flask for ML APIs",
            "FastAPI Deployment",
            "Docker & Containerization",
            "GitHub Actions CI/CD",
            "BentoML",
            "AWS SageMaker Deployment",
            "Streamlit Web Apps",
        ]
    },
    {
        "id": 16,
        "section": "End-to-End Projects",
        "lectures": [
            "End-to-End ML Project (Regression)",
            "End-to-End Classification Project",
            "End-to-End NLP Project",
            "MLOps Pipeline Project",
            "Capstone - Full Deployment Pipeline",
        ]
    },
]

TOTAL_LECTURES = sum(len(s["lectures"]) for s in COURSE_SECTIONS)
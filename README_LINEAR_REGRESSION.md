# LinearRegression Model Implementation

## Overview
This document describes the replacement of the heuristic model with a proper machine learning LinearRegression model in the MarketPredictor class.

## Changes Made

### 1. Dependencies Updated
- Added `scikit-learn==1.3.0` to `requirements.txt`
- Added `numpy==1.24.3` to `requirements.txt`

### 2. ML Model (`ml_model.py`)
- **Replaced heuristic calculations** with `sklearn.linear_model.LinearRegression`
- **Added proper ML imports**: `LinearRegression`, `StandardScaler`, `train_test_split`, `mean_squared_error`, `r2_score`
- **Implemented two separate models**:
  - Price prediction model: predicts market prices based on harvest amount and total cost
  - Profit prediction model: predicts profits based on market price, harvest amount, and total cost
- **Added feature scaling** using `StandardScaler` for better model performance
- **Implemented train-test split** (80% training, 20% validation) for proper model evaluation
- **Added automatic model retraining** when new data is added or data is cleared
- **Enhanced statistics** with model performance metrics (MSE, R² scores)

### 3. Template Updates (`analytics.html`)
- **Added model information section** displaying:
  - Model type (LinearRegression)
  - Training status
  - Model training confirmation
- **Added performance metrics display** showing:
  - Mean Squared Error (MSE) for both models
  - R² scores for both models
- **Updated "How it Works" section** to explain LinearRegression approach

### 4. New Features
- **Automatic model training** when sufficient data is available (minimum 3 data points)
- **Real-time model evaluation** with performance metrics
- **Feature engineering** using relevant agricultural variables
- **Continuous learning** - models improve as more data is added

## Technical Details

### Model Architecture
```
Price Prediction Model:
- Features: [harvest_amount, total_cost]
- Target: market_price
- Algorithm: LinearRegression

Profit Prediction Model:
- Features: [market_price, harvest_amount, total_cost]
- Target: net_profit
- Algorithm: LinearRegression
```

### Training Process
1. **Data Preparation**: Extract features and targets from user data
2. **Feature Scaling**: Normalize features using StandardScaler
3. **Train-Test Split**: 80% for training, 20% for validation
4. **Model Training**: Fit LinearRegression on training data
5. **Performance Evaluation**: Calculate MSE and R² on test data
6. **Model Storage**: Keep trained models in memory for predictions

### Prediction Process
1. **Feature Extraction**: Use average values from recent data
2. **Feature Scaling**: Apply same scaling used during training
3. **Model Inference**: Generate predictions using trained models
4. **Post-processing**: Ensure predictions are reasonable (e.g., non-negative prices)

## Benefits of LinearRegression Over Heuristic Model

### Before (Heuristic)
- Simple averages and trends
- Random variations added for "realism"
- No statistical validation
- Limited learning capability

### After (LinearRegression)
- **Mathematically sound**: Based on linear relationships between variables
- **Statistically validated**: Performance metrics (MSE, R²) provide confidence
- **Feature-aware**: Considers relationships between harvest amounts, costs, and outcomes
- **Automatically adaptive**: Improves predictions as more data becomes available
- **Professional-grade**: Uses industry-standard scikit-learn implementation

## Usage

### Adding Data
```python
market_predictor.add_user_data(
    user_id=1,
    market_price=100.0,
    harvest_amount=50.0,
    total_cost=2000.0,
    total_revenue=5000.0,
    net_profit=3000.0
)
```

### Making Predictions
```python
# Price predictions
price_predictions, error = market_predictor.predict_future_prices(periods=12)

# Profit predictions
profit_predictions, error = market_predictor.predict_future_profits(periods=12)
```

### Getting Model Statistics
```python
stats = market_predictor.get_model_stats()
print(f"Model type: {stats['model_type']}")
print(f"Training status: {stats['training_status']}")
print(f"Performance: {stats['model_performance']}")
```

## Testing
Run the test script to verify the implementation:
```bash
python test_linear_regression.py
```

## Requirements
- Python 3.7+
- scikit-learn 1.3.0
- numpy 1.24.3
- Flask and other existing dependencies

## Future Enhancements
- **Cross-validation** for more robust model evaluation
- **Hyperparameter tuning** for optimal model performance
- **Feature selection** to identify most important variables
- **Model persistence** to save trained models between sessions
- **Ensemble methods** combining multiple algorithms for better predictions

#!/usr/bin/env python3
"""
Test script for the new LinearRegression model in MarketPredictor
"""

import sys
import os

# Add current directory to path to import ml_model
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ml_model import MarketPredictor

def test_linear_regression_model():
    """Test the LinearRegression model functionality."""
    print("Testing LinearRegression Model in MarketPredictor")
    print("=" * 50)
    
    # Create a new instance
    predictor = MarketPredictor()
    
    # Test 1: Initial state
    print("\n1. Testing initial state:")
    stats = predictor.get_model_stats()
    print(f"   - Model type: {stats.get('model_type', 'N/A')}")
    print(f"   - Training status: {stats.get('training_status', 'N/A')}")
    print(f"   - Model trained: {stats.get('model_trained', 'N/A')}")
    
    # Test 2: Add sample data
    print("\n2. Adding sample data...")
    sample_data = [
        {'user_id': 1, 'market_price': 100, 'harvest_amount': 50, 'total_cost': 2000, 'total_revenue': 5000, 'net_profit': 3000},
        {'user_id': 1, 'market_price': 120, 'harvest_amount': 60, 'total_cost': 2400, 'total_revenue': 7200, 'net_profit': 4800},
        {'user_id': 1, 'market_price': 110, 'harvest_amount': 55, 'total_cost': 2200, 'total_revenue': 6050, 'net_profit': 3850},
        {'user_id': 2, 'market_price': 95, 'harvest_amount': 45, 'total_cost': 1800, 'total_revenue': 4275, 'net_profit': 2475},
        {'user_id': 2, 'market_price': 105, 'harvest_amount': 52, 'total_cost': 2080, 'total_revenue': 5460, 'net_profit': 3380}
    ]
    
    for data in sample_data:
        predictor.add_user_data(
            data['user_id'], 
            data['market_price'], 
            data['harvest_amount'], 
            data['total_cost'], 
            data['total_revenue'], 
            data['net_profit']
        )
        print(f"   - Added data: Price={data['market_price']}, Harvest={data['harvest_amount']}, Cost={data['total_cost']}, Profit={data['net_profit']}")
    
    # Test 3: Check model training status
    print("\n3. Checking model training status:")
    stats = predictor.get_model_stats()
    print(f"   - Model type: {stats.get('model_type', 'N/A')}")
    print(f"   - Training status: {stats.get('training_status', 'N/A')}")
    print(f"   - Model trained: {stats.get('model_trained', 'N/A')}")
    print(f"   - Total data points: {stats.get('total_data_points', 'N/A')}")
    
    # Test 4: Check model performance
    if 'model_performance' in stats:
        print("\n4. Model performance metrics:")
        for model_name, metrics in stats['model_performance'].items():
            print(f"   - {model_name}:")
            if 'error' in metrics:
                print(f"     Error: {metrics['error']}")
            else:
                print(f"     MSE: {metrics.get('mse', 'N/A')}")
                print(f"     R² Score: {metrics.get('r2_score', 'N/A')}")
    
    # Test 5: Make predictions
    print("\n5. Testing predictions:")
    
    # Price predictions
    price_predictions, price_error = predictor.predict_future_prices(periods=3)
    if price_error:
        print(f"   - Price prediction error: {price_error}")
    else:
        print("   - Price predictions:")
        for pred in price_predictions:
            print(f"     {pred['date']}: Rs. {pred['predicted_price']}")
    
    # Profit predictions
    profit_predictions, profit_error = predictor.predict_future_profits(periods=3)
    if profit_error:
        print(f"   - Profit prediction error: {profit_error}")
    else:
        print("   - Profit predictions:")
        for pred in profit_predictions:
            print(f"     {pred['date']}: Rs. {pred['predicted_profit']}")
    
    # Test 6: Test with user-specific data
    print("\n6. Testing user-specific statistics:")
    user_stats = predictor.get_model_stats(user_id=1)
    print(f"   - User 1 data points: {user_stats.get('total_data_points', 'N/A')}")
    print(f"   - User 1 avg price: Rs. {user_stats.get('avg_market_price', 'N/A')}")
    print(f"   - User 1 avg profit: Rs. {user_stats.get('avg_profit', 'N/A')}")
    
    print("\n" + "=" * 50)
    print("LinearRegression model test completed!")
    
    return True

if __name__ == "__main__":
    try:
        test_linear_regression_model()
    except Exception as e:
        print(f"Error during testing: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

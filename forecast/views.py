from django.shortcuts import render
from .utils import get_prediction

def predict_price(request):
    predictions = get_prediction()
    return render(request, 'forecast/predict.html', {
        'forecast': predictions
    })

from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Forecast
from .serializers import ForecastSerializer
from datetime import date, timedelta
import numpy as np
from sklearn.linear_model import LinearRegression

class ForecastViewSet(viewsets.ModelViewSet):
    queryset = Forecast.objects.all()
    serializer_class = ForecastSerializer

class PredictionView(APIView):
    def get(self, request, format=None):
        forecasts = Forecast.objects.order_by('calculation_date')
        count = forecasts.count()

        if count == 0:
            return Response({'error': 'No forecast data available'}, status=404)

        today = date.today()
        days_in_year = 366 if (today.year % 4 == 0 and today.year % 100 != 0) or (today.year % 400 == 0) else 365
        end_of_year_day = days_in_year

        if count == 1:
            latest_forecast = forecasts.first()
            day_of_year = latest_forecast.calculation_date.timetuple().tm_yday

            if latest_forecast.sales:
                predicted_sales = (latest_forecast.sales / day_of_year) * days_in_year
            else:
                predicted_sales = None

            if latest_forecast.operating_profit:
                predicted_operating_profit = (latest_forecast.operating_profit / day_of_year) * days_in_year
            else:
                predicted_operating_profit = None
        else:
            # 선형 회귀
            X = np.array([f.calculation_date.timetuple().tm_yday for f in forecasts]).reshape(-1, 1)

            # 매출 예측
            y_sales = np.array([f.sales for f in forecasts if f.sales is not None])
            if len(y_sales) > 1:
                X_sales = np.array([f.calculation_date.timetuple().tm_yday for f in forecasts if f.sales is not None]).reshape(-1, 1)
                model_sales = LinearRegression()
                model_sales.fit(X_sales, y_sales)
                predicted_sales = model_sales.predict(np.array([[end_of_year_day]]))[0]
            else:
                predicted_sales = None

            # 영업이익 예측
            y_op = np.array([f.operating_profit for f in forecasts if f.operating_profit is not None])
            if len(y_op) > 1:
                X_op = np.array([f.calculation_date.timetuple().tm_yday for f in forecasts if f.operating_profit is not None]).reshape(-1, 1)
                model_op = LinearRegression()
                model_op.fit(X_op, y_op)
                predicted_operating_profit = model_op.predict(np.array([[end_of_year_day]]))[0]
            else:
                predicted_operating_profit = None

        return Response({
            'predicted_sales': predicted_sales,
            'predicted_operating_profit': predicted_operating_profit
        })

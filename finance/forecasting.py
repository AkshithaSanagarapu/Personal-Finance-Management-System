import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

def forecast(rows):
    if not rows:
        return {'amount': None, 'method': 'No history'}
    frame = pd.DataFrame(rows)
    frame['date'] = pd.to_datetime(frame['date'])
    frame['amount'] = frame['amount'].astype(float)
    series = frame.set_index('date')['amount'].resample('MS').sum()
    if len(series) < 6:
        return {'amount': round(float(series.mean()), 2), 'method': 'Historical mean (limited history)'}
    try:
        value = float(ARIMA(series, order=(1, 1, 0)).fit().forecast(1).iloc[0])
        return {'amount': round(max(0, value), 2), 'method': 'ARIMA(1,1,0)'}
    except (ValueError, ArithmeticError):
        return {'amount': round(float(series.mean()), 2), 'method': 'Historical mean (fallback)'}

def daily_forecast_data(rows):
    if not rows:
        return {'days': [], 'categories': {}, 'history': [], 'method': 'No history'}
    frame = pd.DataFrame(rows)
    frame['date'] = pd.to_datetime(frame.date)
    frame['amount'] = frame.amount.astype(float)
    end = frame.date.max()
    dates = pd.date_range(end + pd.Timedelta(days=1), periods=30)
    cats = {}
    totals = [0.0] * 30
    methods = set()
    for cat, g in frame.groupby('category'):
        s = g.groupby('date').amount.sum().reindex(pd.date_range(frame.date.min(), end), fill_value=0)
        try:
            if len(s) < 7 or s.nunique() < 2:
                raise ValueError()
            vals = ARIMA(s, order=(1, 1, 0)).fit().forecast(30).clip(lower=0).tolist()
            methods.add('ARIMA')
        except (ValueError, ArithmeticError, RuntimeError):
            vals = [float(s.mean())] * 30
            methods.add('Historical mean')
        cats[cat] = round(sum(vals), 2)
        totals = [a + b for a, b in zip(totals, vals)]
    return {'days': [{'date': str(d.date()), 'amount': round(v, 2)} for d, v in zip(dates, totals)], 'categories': cats, 'history': [{'date': str(d.date()), 'amount': float(v)} for d, v in frame.groupby('date').amount.sum().items()], 'method': ', '.join(sorted(methods))}

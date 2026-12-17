import json,csv
from datetime import date
from decimal import Decimal, InvalidOperation
from django.urls import path
from django.http import JsonResponse,HttpResponse
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods
from django.db import IntegrityError
from .models import Transaction,Budget
from .ml import categorize,forecast

def body(r): return json.loads(r.body or '{}')
def error(msg,status=400): return JsonResponse({'error':msg},status=status)
def amount(d):
    n=Decimal(str(d['amount'])); assert n.is_finite() and 0<n<=Decimal('9999999999.99'); return n.quantize(Decimal('.01'))
@ensure_csrf_cookie
def session(r): return JsonResponse({'user':r.user.username if r.user.is_authenticated else None})
@require_http_methods(['POST'])
def auth(r,action):
    try:
        d=body(r)
        if action=='logout': logout(r); return JsonResponse({'user':None})
        if action=='register':
            if len(d['password'])<8 or not d['username'].strip(): return error('Username and password of at least 8 characters required')
            User.objects.create_user(username=d['username'],password=d['password'])
        elif action!='login': return error('Unknown action',404)
        u=authenticate(r,username=d['username'],password=d['password'])
        if not u: return error('Invalid credentials',401)
        login(r,u); return JsonResponse({'user':u.username})
    except (KeyError,ValueError,IntegrityError): return error('Invalid input or username already exists')
@require_http_methods(['GET','POST','PUT','DELETE'])
def transactions(r,pk=None):
    if not r.user.is_authenticated:return error('Sign in required',401)
    qs=Transaction.objects.filter(user=r.user)
    if r.method=='GET':return JsonResponse(list(qs.order_by('-date','-id').values('id','description','category','kind','amount','date')),safe=False)
    obj=qs.filter(pk=pk).first() if pk else None
    if r.method in ['PUT','DELETE'] and not obj:return error('Not found',404)
    if r.method=='DELETE':obj.delete();return JsonResponse({'ok':True})
    try:
        d=body(r); kind=d['kind']; assert kind in ['income','expense']; desc=d['description'].strip(); assert 0<len(desc)<=200
        category=d.get('category','').strip() or ('Income' if kind=='income' else categorize(desc,qs.filter(kind='expense').values_list('description','category'))); assert len(category)<=60
        obj=obj or Transaction(user=r.user); obj.description=desc;obj.kind=kind;obj.category=category;obj.amount=amount(d);obj.date=date.fromisoformat(d['date']);obj.save();return JsonResponse({'id':obj.pk})
    except (KeyError,ValueError,AssertionError,InvalidOperation):return error('Invalid transaction')
@require_http_methods(['GET','POST','DELETE'])
def budgets(r,pk=None):
    if not r.user.is_authenticated:return error('Sign in required',401)
    qs=Budget.objects.filter(user=r.user)
    if r.method=='GET':return JsonResponse(list(qs.values('id','category','month','amount')),safe=False)
    if r.method=='DELETE':qs.filter(pk=pk).delete();return JsonResponse({'ok':True})
    try:
        d=body(r); category=d['category'].strip();assert 0<len(category)<=60
        qs.update_or_create(category=category,month=date.fromisoformat(d['month']+'-01'),defaults={'amount':amount(d)});return JsonResponse({'ok':True})
    except (KeyError,ValueError,AssertionError,InvalidOperation):return error('Invalid budget')
def insights(r):
    if not r.user.is_authenticated:return error('Sign in required',401)
    qs=Transaction.objects.filter(user=r.user,kind='expense');return JsonResponse(forecast(list(qs.values('date','amount'))))
def report(r):
    if not r.user.is_authenticated:return error('Sign in required',401)
    response=HttpResponse(content_type='text/csv');response['Content-Disposition']='attachment; filename="transactions.csv"';w=csv.writer(response);w.writerow(['Date','Description','Category','Type','Amount'])
    for t in Transaction.objects.filter(user=r.user):w.writerow([t.date,*["'"+s if s.startswith(('=','+','-','@','\t','\r')) else s for s in [t.description,t.category]],t.kind,t.amount])
    return response
urlpatterns=[path('api/session/',session),path('api/auth/<str:action>/',auth),path('api/transactions/',transactions),path('api/transactions/<int:pk>/',transactions),path('api/budgets/',budgets),path('api/budgets/<int:pk>/',budgets),path('api/insights/',insights),path('api/report/',report)]

from .models import Preference
from django.db.models import Sum
from datetime import timedelta
@require_http_methods(['GET','POST'])
def preferences(r):
    if not r.user.is_authenticated:return error('Sign in required',401)
    p,_=Preference.objects.get_or_create(user=r.user)
    if r.method=='POST':
        try:
            d=body(r); currency=d.get('currency',p.currency); limit=Decimal(str(d.get('daily_limit',p.daily_limit))); sources=d.get('sources',p.sources)
            assert currency in ['INR','USD','EUR','GBP','CAD','AUD'] and limit.is_finite() and 0<=limit<10000000000 and isinstance(sources,list) and all(isinstance(s,str) and 0<len(s)<=60 for s in sources)
            p.currency=currency;p.daily_limit=limit;p.sources=sources;p.save()
            for k in ['first_name','last_name','email']:
                if k in d:setattr(r.user,k,str(d[k])[:150])
            r.user.save()
        except (ValueError,AssertionError,InvalidOperation):return error('Invalid preferences')
    return JsonResponse(dict(currency=p.currency,daily_limit=str(p.daily_limit),sources=p.sources,first_name=r.user.first_name,last_name=r.user.last_name,email=r.user.email))
def daily_forecast(r):
    if not r.user.is_authenticated:return error('Sign in required',401)
    import pandas as pd
    from statsmodels.tsa.arima.model import ARIMA
    qs=Transaction.objects.filter(user=r.user,kind='expense'); rows=list(qs.values('date','amount','category'))
    if not rows:return JsonResponse({'days':[],'categories':{},'history':[],'method':'No history'})
    frame=pd.DataFrame(rows);frame['date']=pd.to_datetime(frame.date);frame['amount']=frame.amount.astype(float)
    end=frame.date.max(); dates=pd.date_range(end+pd.Timedelta(days=1),periods=30); cats={}; totals=[0.]*30; methods=set()
    for cat,g in frame.groupby('category'):
        s=g.groupby('date').amount.sum().reindex(pd.date_range(frame.date.min(),end),fill_value=0)
        try:
            if len(s)<7 or s.nunique()<2:raise ValueError()
            vals=ARIMA(s,order=(1,1,0)).fit().forecast(30).clip(lower=0).tolist();methods.add('ARIMA')
        except (ValueError,ArithmeticError,RuntimeError):vals=[float(s.mean())]*30;methods.add('Historical mean')
        cats[cat]=round(sum(vals),2);totals=[a+b for a,b in zip(totals,vals)]
    return JsonResponse({'days':[{'date':str(d.date()),'amount':round(v,2)} for d,v in zip(dates,totals)],'categories':cats,'history':[{'date':str(d.date()),'amount':float(v)} for d,v in frame.groupby('date').amount.sum().items()],'method':', '.join(sorted(methods))})
urlpatterns += [path('api/preferences/',preferences),path('api/daily-forecast/',daily_forecast)]

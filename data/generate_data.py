# File: data/generate_data.py | Run: python data/generate_data.py
import pandas as pd, numpy as np, random
from datetime import date, timedelta
np.random.seed(42); random.seed(42)
REPS = ['Amit Sharma','Priya Singh','Rahul Verma','Neha Gupta',
'Vikram Joshi','Sunita Patel','Arjun Mehta','Kavita Rao']
REGIONS = ['North','South','East','West']
PRODUCTS= ['CRM Pro','CRM Starter','Analytics Suite','HR Module',
'Finance Pro','Payroll Lite','ERP Core','ERP Plus',
'Support Desk','Marketing Hub','BI Dashboard','Cloud Backup']
CHANNELS= ['Direct','Partner','Inbound','Outbound']
REP_REGION = dict(zip(REPS,['North','South','East','West']*2))
# nnn 1. FACT TABLE: Sales_Fact.csv nnnnnnnnnnnnnnnnnnnnnnnnnnn
# One row per sale. Contains all measurable facts (revenue, targets, deals).
rows = []
start = date(2025, 5, 1)
for i in range(2400):
    rep = random.choice(REPS)
    rows.append({
        'sale_id'    : f'S{i+1:04d}',
        'date'       : (start + timedelta(days=random.randint(0,364))).strftime('%Y-%m-%d'),
        'rep_name'   : rep,
        'region'     : REP_REGION[rep],
        'product'    : random.choice(PRODUCTS),
        'channel'    : random.choice(CHANNELS),
        'revenue'    : round(random.uniform(15000, 450000), 2),
        'target'     : round(random.uniform(80000, 500000), 2),
        'deals_won'  : random.randint(1, 8),
        'deals_lost' : random.randint(0, 5),
        'stage'      : random.choice(['Closed Won','Closed Lost','Negotiation'])
    })

pd.DataFrame(rows).to_csv('data/Sales_Fact.csv', index=False)
print('Sales_Fact.csv: 2400 rows')
# nnn 2. DIMENSION: Calendar.csv nnnnnnnnnnnnnnnnnnnnnnnnnnnnn
# One row per date. Power BI needs this for time intelligence DAX.
dates = pd.date_range('2025-05-01','2026-04-30')
cal = pd.DataFrame({'date': dates.strftime('%Y-%m-%d')})
cal['year'] = dates.year
cal['month_number']= dates.month
cal['month_name'] = dates.strftime('%B')
cal['quarter'] = 'Q' + dates.quarter.astype(str)
cal['week'] = dates.isocalendar().week.values
cal['day_name'] = dates.strftime('%A')
cal.to_csv('data/Calendar.csv', index=False)
print('Calendar.csv: 366 rows')
# nnn 3. DIMENSION: Reps.csv nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn
pd.DataFrame({
'rep_name' : REPS,
'region' : ['North','South','East','West']*2,
'team' : ['Enterprise','SMB','Enterprise','SMB']*2,
'annual_quota': [1800000,1200000,1500000,1100000,1600000,1300000,1400000,1000000],
'hire_year' : [2019,2021,2020,2022,2018,2023,2021,2022]
}).to_csv('data/Reps.csv', index=False)
print('Reps.csv: 8 rows')
# nnn 4. DIMENSION: Products.csv nnnnnnnnnnnnnnnnnnnnnnnnnnnnn
CATS = ['CRM','CRM','Analytics','HR','Finance','Finance','ERP','ERP','Support','Marketing',' BI','Cloud']
TIERS = ['Mid','Low','High','Mid','High','Low','High','High','Low','Mid','High','Mid']
pd.DataFrame({'product':PRODUCTS,'category':CATS,'price_tier':TIERS,
'list_price':[45000,18000,120000,35000,95000,22000,180000,250000,12000,55000,88000,30000]
}).to_csv('data/Products.csv', index=False)
print('Products.csv: 12 rows')
# nnn 5. DIMENSION: Regions.csv nnnnnnnnnnnnnnnnnnnnnnnnnnnnnn
pd.DataFrame({'region':REGIONS,'zone':[r+' Zone' for r in REGIONS],
'zone_head':['Ramesh Kumar','Sundar Lal','Asha Trivedi','Mohan Puri'],
'state_count':[8,6,7,9]
}).to_csv('data/Regions.csv', index=False)
print('Regions.csv: 4 rows')
print('All 5 CSVs generated successfully!')

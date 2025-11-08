# generate_data.py
# --- V3: The "Portfolio-Grade" Realistic Version ---

import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# --- 1. CONFIGURATION ---
NUM_USERS = 5000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

print(f"Generating portfolio-grade, volatile data for {NUM_USERS} users...")

# --- 2. GENERATE USERS ---
users_data = []
for _ in range(NUM_USERS):
    users_data.append({
        'user_id': fake.uuid4(),
        'signup_date': fake.date_time_between(start_date=START_DATE, end_date=END_DATE)
    })
users_df = pd.DataFrame(users_data)
users_df.to_csv('users.csv', index=False)
print("✅ users.csv generated.")

# --- 3. GENERATE ACQUISITION ---
channels = ['ppc', 'affiliate', 'seo', 'direct']
sources = {
    'ppc': ['google_ads', 'linkedin_ads', 'bing_ads'],
    'affiliate': ['affiliate_partner_A', 'affiliate_partner_B', 'affiliate_partner_C'],
    'seo': ['google_organic', 'bing_organic', 'other_organic'],
    'direct': ['direct']
}
acquisition_data = []
for user_id in users_df['user_id']:
    channel = np.random.choice(channels, p=[0.4, 0.3, 0.2, 0.1])
    source = np.random.choice(sources[channel])
    acquisition_data.append({
        'user_id': user_id,
        'channel': channel,
        'source': source
    })
acquisition_df = pd.DataFrame(acquisition_data)
acquisition_df.to_csv('acquisition.csv', index=False)
print("✅ acquisition.csv generated.")

# --- 4. GENERATE TRANSACTIONS (SUBSCRIPTIONS) ---
plans = {
    'basic': {'price': 19.99},
    'pro': {'price': 49.99},
    'enterprise': {'price': 199.99}
}
plan_names = list(plans.keys())

transactions_data = []
for _, user in users_df.iterrows():
    signup_date = user['signup_date']
    
    # --- SENIOR-LEVEL CHANGE V3 ---
    # We now link customer QUALITY (plan) and RETENTION (churn) to the year
    if signup_date.year == 2023:
        CHURN_RATE = 0.08  # 8% churn (Good, loyal users)
        # Good users buy good plans
        plan_weights = [0.4, 0.5, 0.1] # 40% basic, 50% pro, 10% enterprise
    else:
        CHURN_RATE = 0.15  # 15% churn (Bad, "tire-kicker" users)
        # Bad users buy cheap plans
        plan_weights = [0.7, 0.25, 0.05] # 70% basic, 25% pro, 5% enterprise
    # --- END CHANGE ---
        
    current_date = signup_date
    plan_name = np.random.choice(plan_names, p=plan_weights)
    plan_price = plans[plan_name]['price']
    
    while current_date < END_DATE:
        transactions_data.append({
            'transaction_id': fake.uuid4(),
            'user_id': user['user_id'],
            'transaction_date': current_date + timedelta(minutes=random.randint(1, 59)),
            'plan': plan_name,
            'revenue': plan_price
        })
        
        if np.random.rand() < CHURN_RATE:
            break
            
        current_date += timedelta(days=random.randint(29, 31))

transactions_df = pd.DataFrame(transactions_data)
transactions_df.to_csv('transactions.csv', index=False)
print(f"✅ transactions.csv (portfolio-grade) generated ({len(transactions_df)} rows).")

# --- 5. GENERATE MARKETING SPEND ---
spend_data = []
all_sources = [s for sublist in sources.values() for s in sublist if s != 'direct']

for day in pd.date_range(start=START_DATE, end=END_DATE):
    spending_sources = np.random.choice(all_sources, size=random.randint(3, len(all_sources)), replace=False)
    for source in spending_sources:
        channel = [k for k, v in sources.items() if source in v][0]
        
        # This logic is still correct (2024 cost is higher)
        if day.year == 2023:
            # Low, efficient spend
            if channel == 'ppc':
                cost = np.random.normal(loc=100, scale=20) 
            elif channel == 'affiliate':
                cost = np.random.normal(loc=60, scale=10)
            else:
                cost = np.random.normal(loc=30, scale=5)
        else:
            # High, "scaling" spend
            if channel == 'ppc':
                cost = np.random.normal(loc=220, scale=40) # 2.2x cost
            elif channel == 'affiliate':
                cost = np.random.normal(loc=150, scale=30) # 2.5x cost
            else:
                cost = np.random.normal(loc=50, scale=5)
            
        spend_data.append({
            'spend_date': day.date(),
            'channel': channel,
            'source': source,
            'cost': max(10.0, round(cost, 2))
        })

spend_df = pd.DataFrame(spend_data)
spend_df.to_csv('spend.csv', index=False)
print(f"✅ spend.csv (volatile) generated ({len(spend_df)} rows).")
print("\n--- All portfolio-grade data generated! ---")
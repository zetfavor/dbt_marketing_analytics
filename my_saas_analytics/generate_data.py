# generate_data.py
# You'll need to install these: pip install pandas numpy faker
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# --- 1. CONFIGURATION ---
NUM_USERS = 5000
NUM_SPEND_DAYS = 365
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

print(f"Generating data for {NUM_USERS} users...")

# --- 2. GENERATE USERS ---
# (Represents your raw `prod.users` table)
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
# (Represents your `prod.attribution` table)
# We'll create more realistic, weighted sources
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
# (Represents your `prod.payments` table)
# This is the most complex. We simulate recurring revenue and churn.
plans = {
    'basic': {'price': 19.99, 'weight': 0.5},
    'pro': {'price': 49.99, 'weight': 0.4},
    'enterprise': {'price': 199.99, 'weight': 0.1}
}
plan_names = list(plans.keys())
plan_weights = [details['weight'] for details in plans.values()]
CHURN_RATE = 0.1 # 10% chance to churn each month

transactions_data = []
for _, user in users_df.iterrows():
    signup_date = user['signup_date']
    current_date = signup_date
    plan_name = np.random.choice(plan_names, p=plan_weights)
    plan_price = plans[plan_name]['price']
    
    # Loop for each month the user *might* be active
    while current_date < END_DATE:
        # 1. Add the transaction for the current period
        transactions_data.append({
            'transaction_id': fake.uuid4(),
            'user_id': user['user_id'],
            'transaction_date': current_date + timedelta(minutes=random.randint(1, 59)), # Add jitter
            'plan': plan_name,
            'revenue': plan_price
        })
        
        # 2. Check for churn
        if np.random.rand() < CHURN_RATE:
            break # This user has churned
            
        # 3. Move to the next "billing" date (approx. 30 days)
        current_date += timedelta(days=random.randint(29, 31))

transactions_df = pd.DataFrame(transactions_data)
transactions_df.to_csv('transactions.csv', index=False)
print(f"✅ transactions.csv generated ({len(transactions_df)} rows).")

# --- 5. GENERATE MARKETING SPEND ---
# (Represents your `mktg.spend_reports` table)
spend_data = []
all_sources = [s for sublist in sources.values() for s in sublist if s != 'direct']

for day in pd.date_range(start=START_DATE, end=END_DATE):
    # Not all sources spend every day
    spending_sources = np.random.choice(all_sources, size=random.randint(3, len(all_sources)), replace=False)
    for source in spending_sources:
        # Get the channel for the source
        channel = [k for k, v in sources.items() if source in v][0]
        
        # Base cost + random noise
        if channel == 'ppc':
            cost = np.random.normal(loc=150, scale=30)
        elif channel == 'affiliate':
            cost = np.random.normal(loc=80, scale=15)
        else: # seo
            cost = np.random.normal(loc=40, scale=5) # e.g., agency fees
            
        spend_data.append({
            'spend_date': day.date(),
            'channel': channel,
            'source': source,
            'cost': max(10.0, round(cost, 2)) # Ensure cost is positive
        })

spend_df = pd.DataFrame(spend_data)
spend_df.to_csv('spend.csv', index=False)
print(f"✅ spend.csv generated ({len(spend_df)} rows).")
print("\n--- All data generated! ---")
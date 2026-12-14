import csv

# Load campaign data from CSV file
def load_campaigns():
    with open("campaigns.csv", "r", newline="") as file:
        reader = csv.DictReader(file)
        campaigns = list(reader)

    return campaigns


# Load all campaign records
campaigns = load_campaigns()

print("===================================")
print(" MARKETING CAMPAIGN PERFORMANCE TRACKER")
print("===================================")

print("Total campaigns loaded:", len(campaigns))

# Calculate campaign performance
def calculate_kpis(campaign):
    impressions = int(campaign["impressions"])
    clicks = int(campaign["clicks"])
    conversions = int(campaign["conversions"])
    spend = float(campaign["spend"])

    ctr = (clicks / impressions * 100) if impressions > 0 else None

    conversion_rate = (
        conversions / clicks * 100 if clicks > 0 else None
    )

    cpc = spend / clicks if clicks > 0 else None

    cpa = spend / conversions if conversions > 0 else None

    return ctr, conversion_rate, cpc, cpa


# Display campaign performance
print("\nCAMPAIGN PERFORMANCE REPORT")
print("-" * 90)

for campaign in campaigns:
    ctr, conversion_rate, cpc, cpa = calculate_kpis(campaign)

    print("\nCampaign:", campaign["campaign_name"])
    print("Channel:", campaign["channel"])
    print("CTR:", f"{ctr:.2f}%" if ctr is not None else "N/A")
    print("Conversion Rate:",
          f"{conversion_rate:.2f}%" if conversion_rate is not None else "N/A")
    print("CPC:", f"Rs. {cpc:.2f}" if cpc is not None else "N/A")
    print("CPA:", f"Rs. {cpa:.2f}" if cpa is not None else "N/A")

    # Channel-wise performance summary
print("\nCHANNEL-WISE PERFORMANCE SUMMARY")
print("=" * 40)

channel_summary = {}

for campaign in campaigns:
    channel = campaign["channel"]

    if channel not in channel_summary:
        channel_summary[channel] = {
            "clicks": 0,
            "conversions": 0,
            "spend": 0
        }

    channel_summary[channel]["clicks"] += int(campaign["clicks"])
    channel_summary[channel]["conversions"] += int(campaign["conversions"])
    channel_summary[channel]["spend"] += float(campaign["spend"])

for channel, data in channel_summary.items():
    print("\nChannel:", channel)
    print("Clicks:", data["clicks"])
    print("Conversions:", data["conversions"])
    print("Total Spend: Rs.", data["spend"])

    # Find the best performing channel
best_channel = max(
    channel_summary,
    key=lambda ch: channel_summary[ch]["conversions"]
)

print("\nBEST PERFORMING CHANNEL")
print("=======================")
print("Channel:", best_channel)
print("Conversions:",
      channel_summary[best_channel]["conversions"])

# Overall campaign statistics
total_clicks = sum(int(c["clicks"]) for c in campaigns)
total_conversions = sum(int(c["conversions"]) for c in campaigns)
total_spend = sum(float(c["spend"]) for c in campaigns)

print("\nOVERALL CAMPAIGN STATISTICS")
print("===========================")
print("Total Clicks:", total_clicks)
print("Total Conversions:", total_conversions)
print("Total Spending: Rs.", total_spend)

# Overall conversion rate
if total_clicks > 0:
    overall_conversion_rate = (
        total_conversions / total_clicks
    ) * 100
else:
    overall_conversion_rate = 0

print("\nOVERALL CONVERSION RATE")
print("=======================")
print(f"{overall_conversion_rate:.2f}%")

# Overall CPC and CPA
overall_cpc = total_spend / total_clicks if total_clicks > 0 else 0

overall_cpa = total_spend / total_conversions if total_conversions > 0 else 0

print("\nOVERALL COST ANALYSIS")
print("=====================")
print(f"Overall CPC: Rs. {overall_cpc:.2f}")
print(f"Overall CPA: Rs. {overall_cpa:.2f}")

# Final project summary
print("\nFINAL PROJECT SUMMARY")
print("=" * 40)

print("Total Campaigns:", len(campaigns))
print("Best Channel:", best_channel)
print("Total Clicks:", total_clicks)
print("Total Conversions:", total_conversions)
print(f"Conversion Rate: {overall_conversion_rate:.2f}%")
print(f"Total Spending: Rs. {total_spend:.2f}")

print("\nPROJECT COMPLETED SUCCESSFULLY!")
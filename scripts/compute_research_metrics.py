from pathlib import Path
import pandas as pd


# ---------------------------------------------------------
# Nassau Candy Shipping Analysis
# Reproducible Research Metrics
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

PROCESSED_FILE = DATA_DIR / "processed_nassau_candy.csv"
ROUTE_FILE = DATA_DIR / "route_analysis.csv"


def main():
    print("=" * 70)
    print("NASSAU CANDY RESEARCH METRICS")
    print("=" * 70)

    # -----------------------------------------------------
    # Load processed dataset
    # -----------------------------------------------------
    if not PROCESSED_FILE.exists():
        raise FileNotFoundError(
            f"Processed dataset not found: {PROCESSED_FILE}"
        )

    df = pd.read_csv(PROCESSED_FILE)

    print("\nDATASET SCOPE")
    print("-" * 70)

    print(f"Shipment Records: {len(df):,}")

    if "Order ID" in df.columns:
        print(f"Unique Orders: {df['Order ID'].nunique():,}")

    if "Factory" in df.columns:
        print(f"Factories: {df['Factory'].nunique():,}")

    if "State/Province" in df.columns:
        print(f"States/Provinces: {df['State/Province'].nunique():,}")

    if "Region" in df.columns:
        print(f"Regions: {df['Region'].nunique():,}")

    if "Ship Mode" in df.columns:
        print(f"Shipping Modes: {df['Ship Mode'].nunique():,}")

    if "Route" in df.columns:
        print(f"Factory-to-State Routes: {df['Route'].nunique():,}")

    if "Factory" in df.columns and "Region" in df.columns:
        factory_region_routes = df[["Factory", "Region"]].drop_duplicates()
        print(
            f"Factory-to-Region Routes: "
            f"{len(factory_region_routes):,}"
        )

    # -----------------------------------------------------
    # Shipping Lead Time
    # -----------------------------------------------------
    lead_col = "Shipping Lead Time"

    if lead_col in df.columns:
        lead_time = pd.to_numeric(
            df[lead_col], errors="coerce"
        ).dropna()

        print("\nSHIPPING LEAD TIME")
        print("-" * 70)
        print(f"Count: {len(lead_time):,}")
        print(f"Mean: {lead_time.mean():.2f} days")
        print(f"Minimum: {lead_time.min():.0f} days")
        print(f"Median: {lead_time.median():.0f} days")
        print(f"75th Percentile: {lead_time.quantile(0.75):.0f} days")
        print(f"Maximum: {lead_time.max():.0f} days")

        delay_threshold = lead_time.quantile(0.75)

        print(f"Delay Threshold: {delay_threshold:.0f} days")

    # -----------------------------------------------------
    # Ship Mode Analysis
    # -----------------------------------------------------
    if "Ship Mode" in df.columns and lead_col in df.columns:
        print("\nSHIP MODE PERFORMANCE")
        print("-" * 70)

        mode_data = (
            df.groupby("Ship Mode")
            .agg(
                Shipment_Records=("Ship Mode", "size"),
                Average_Lead_Time=(lead_col, "mean"),
            )
            .sort_values("Average_Lead_Time")
        )

        print(mode_data.to_string(float_format=lambda x: f"{x:.2f}"))

    # -----------------------------------------------------
    # Region Analysis
    # -----------------------------------------------------
    if "Region" in df.columns and lead_col in df.columns:
        print("\nREGION PERFORMANCE")
        print("-" * 70)

        region_data = (
            df.groupby("Region")
            .agg(
                Shipment_Records=("Region", "size"),
                Average_Lead_Time=(lead_col, "mean"),
            )
            .sort_values("Average_Lead_Time")
        )

        print(region_data.to_string(float_format=lambda x: f"{x:.2f}"))

    # -----------------------------------------------------
    # Route Analysis
    # -----------------------------------------------------
    if ROUTE_FILE.exists():
        route_df = pd.read_csv(ROUTE_FILE)

        print("\nROUTE ANALYSIS")
        print("-" * 70)
        print(f"Route Records: {len(route_df):,}")

        if "Route_Efficiency_Score" in route_df.columns:
            print(
                f"Minimum Efficiency Score: "
                f"{route_df['Route_Efficiency_Score'].min():.2f}"
            )
            print(
                f"Maximum Efficiency Score: "
                f"{route_df['Route_Efficiency_Score'].max():.2f}"
            )

        if "Average_Lead_Time" in route_df.columns:
            fastest = route_df.loc[
                route_df["Average_Lead_Time"].idxmin()
            ]

            slowest = route_df.loc[
                route_df["Average_Lead_Time"].idxmax()
            ]

            print("\nFastest Recorded Route:")
            print(f"Route: {fastest['Route']}")
            print(
                f"Average Lead Time: "
                f"{fastest['Average_Lead_Time']:.2f} days"
            )

            print("\nSlowest Recorded Route:")
            print(f"Route: {slowest['Route']}")
            print(
                f"Average Lead Time: "
                f"{slowest['Average_Lead_Time']:.2f} days"
            )

    else:
        print("\nRoute analysis file not found.")

    # -----------------------------------------------------
    # Data integrity note
    # -----------------------------------------------------
    print("\nDATA INTERPRETATION")
    print("-" * 70)
    print(
        "Order Date and Ship Date values are retained as recorded "
        "in the supplied dataset."
    )
    print(
        "Shipping Lead Time is calculated from those recorded dates "
        "without artificial modification or capping."
    )
    print(
        "The resulting lead times represent recorded dataset "
        "intervals and are not independently verified real-world "
        "delivery durations."
    )

    print("\n" + "=" * 70)
    print("RESEARCH METRICS COMPUTATION COMPLETED")
    print("=" * 70)


if __name__ == "__main__":
    main()
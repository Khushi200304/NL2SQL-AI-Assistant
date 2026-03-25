import re


class SQLGenerator:

    def __init__(self):
        self.table = "orders"

    def generate_sql(self, query):
        q = query.lower().strip()

        # -----------------------------
        # COUNT QUERIES
        # -----------------------------
        if "count" in q or "number of orders" in q:
            if "per region" in q:
                return f"""
SELECT Region, COUNT(*) AS Total_Orders
FROM {self.table}
GROUP BY Region;
"""
            if "per category" in q:
                return f"""
SELECT Category, COUNT(*) AS Total_Orders
FROM {self.table}
GROUP BY Category;
"""
            return f"SELECT COUNT(*) AS Total_Orders FROM {self.table};"

        # -----------------------------
        # AVERAGE SALES
        # -----------------------------
        if "average sales" in q:
            return f"""
SELECT AVG(Sales) AS Avg_Sales
FROM {self.table};
"""

        # -----------------------------
        # GROUP BY LOGIC
        # -----------------------------
        group_columns = {
            "city": "City",
            "state": "State",
            "region": "Region",
            "category": "Category",
            "sub category": "Sub_Category",
            "segment": "Segment",
            "ship mode": "Ship_Mode"
        }

        for key, column in group_columns.items():
            if f"sales by {key}" in q:
                return f"""
SELECT {column}, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY {column}
ORDER BY Total_Sales DESC;
"""

        # -----------------------------
        # TOP N LOGIC
        # -----------------------------
        top_match = re.search(r'top (\d+)', q)
        if top_match:
            n = top_match.group(1)

            for key, column in group_columns.items():
                if key in q:
                    return f"""
SELECT {column}, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY {column}
ORDER BY Total_Sales DESC
LIMIT {n};
"""

        # -----------------------------
        # BOTTOM N LOGIC
        # -----------------------------
        bottom_match = re.search(r'bottom (\d+)', q)
        if bottom_match:
            n = bottom_match.group(1)

            for key, column in group_columns.items():
                if key in q:
                    return f"""
SELECT {column}, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY {column}
ORDER BY Total_Sales ASC
LIMIT {n};
"""

        # -----------------------------
        # HIGHEST SALES (Single Winner)
        # -----------------------------
        if "highest sales city" in q:
            return f"""
SELECT City, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY City
ORDER BY Total_Sales DESC
LIMIT 1;
"""

        if "highest sales region" in q:
            return f"""
SELECT Region, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Region
ORDER BY Total_Sales DESC
LIMIT 1;
"""

        if "which state has highest sales" in q:
            return f"""
SELECT State, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY State
ORDER BY Total_Sales DESC
LIMIT 1;
"""

        # -----------------------------
        # TOTAL SALES FILTERED BY LOCATION
        # -----------------------------
        location_match = re.search(r'total sales in (.+)', q)
        if location_match:
            location = location_match.group(1).title()

            return f"""
SELECT SUM(Sales) AS Total_Sales
FROM {self.table}
WHERE City = '{location}'
   OR State = '{location}'
   OR Region = '{location}';
"""

        # -----------------------------
        # SEGMENT QUERIES
        # -----------------------------
        if "sales by segment" in q:
            return f"""
SELECT Segment, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Segment
ORDER BY Total_Sales DESC;
"""

        if "which segment has highest sales" in q:
            return f"""
SELECT Segment, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Segment
ORDER BY Total_Sales DESC
LIMIT 1;
"""

        # -----------------------------
        # SHIPPING QUERIES
        # -----------------------------
        if "sales by ship mode" in q:
            return f"""
SELECT Ship_Mode, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Ship_Mode
ORDER BY Total_Sales DESC;
"""

        if "orders shipped by standard class" in q:
            return f"""
SELECT COUNT(*) AS Total_Orders
FROM {self.table}
WHERE Ship_Mode = 'Standard Class';
"""

        # -----------------------------
        # LIST ALL
        # -----------------------------
        if "list all cities" in q:
            return f"SELECT DISTINCT City FROM {self.table};"

        if "list all states" in q:
            return f"SELECT DISTINCT State FROM {self.table};"

        # -----------------------------
        # DEFAULT
        # -----------------------------
        return f"SELECT * FROM {self.table} LIMIT 10;"
import re

class SQLGenerator:

    def __init__(self):
        self.table = "orders"

    def generate_sql(self, query):

        q = query.lower().strip()

        # ======================================
        # 🏙 BOTTOM N CITIES BY SALES (NEW)
        # ======================================
        bottom_match = re.search(r'bottom (\d+)', q)
        if bottom_match and ("city" in q or "cities" in q):
            n = bottom_match.group(1)
            return f"""
SELECT City, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY City
ORDER BY Total_Sales ASC
LIMIT {n};
"""

        # ======================================
        # 📊 NUMBER OF ORDERS PER REGION (NEW)
        # ======================================
        if "number of orders per region" in q:
            return f"""
SELECT Region, COUNT(*) AS Total_Orders
FROM {self.table}
GROUP BY Region
ORDER BY Total_Orders DESC;
"""

        # ======================================
        # 📊 NUMBER OF ORDERS PER CATEGORY (NEW)
        # ======================================
        if "number of orders per category" in q:
            return f"""
SELECT Category, COUNT(*) AS Total_Orders
FROM {self.table}
GROUP BY Category
ORDER BY Total_Orders DESC;
"""

        # ======================================
        # 🏷 WHICH STATE HAS HIGHEST SALES (NEW)
        # ======================================
        if "which state has highest sales" in q:
            return f"""
SELECT State, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY State
ORDER BY Total_Sales DESC
LIMIT 1;
"""

        # ======================================
        # 🌎 WHICH REGION CONTRIBUTES MOST REVENUE (NEW)
        # ======================================
        if "which region contributes most revenue" in q:
            return f"""
SELECT Region, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Region
ORDER BY Total_Sales DESC
LIMIT 1;
"""

        # ======================================
        # 🌍 TOTAL SALES IN [STATE / CITY / REGION]
        # Handles:
        # total sales in california
        # total sales in new york
        # ======================================
        location_match = re.search(r'total sales in (.+)', q)
        if location_match:
            location = location_match.group(1).title()

            return f"""
SELECT SUM(Sales) AS Total_Sales
FROM {self.table}
WHERE State = '{location}'
   OR City = '{location}'
   OR Region = '{location}';
"""

        # ======================================
        # EXISTING FUNCTIONALITIES BELOW
        # ======================================

        # ======================================
        # TOP N SELLING CITIES
        # ======================================
        top_match = re.search(r'top (\d+)', q)

        if top_match and ("city" in q or "cities" in q):
            n = top_match.group(1)

            return f"""
SELECT City, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY City
ORDER BY Total_Sales DESC
LIMIT {n};
"""

        # HIGHEST SALES REGION
        if "highest sales region" in q:
            return f"""
SELECT Region, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Region
ORDER BY Total_Sales DESC
LIMIT 1;
"""

        # HIGHEST SALES CITY
        if "highest sales city" in q:
            return f"""
SELECT City, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY City
ORDER BY Total_Sales DESC
LIMIT 1;
"""

        # WHICH CATEGORY GENERATES MOST REVENUE
        if "which category generates most revenue" in q:
            return f"""
SELECT Category, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Category
ORDER BY Total_Sales DESC
LIMIT 1;
"""
        # TOP SELLING CATEGORY
        if "top selling category" in q or "highest selling category" in q:
            return f"""
        SELECT Category, SUM(Sales) AS Total_Sales
        FROM {self.table}
        GROUP BY Category
        ORDER BY Total_Sales DESC
        LIMIT 1;
        """

        # LOWEST SELLING CATEGORY
        if "lowest selling category" in q:
            return f"""
SELECT Category, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Category
ORDER BY Total_Sales ASC
LIMIT 1;
"""

        # SALES BY REGION
        if "sales by region" in q:
            return f"""
SELECT Region, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Region
ORDER BY Total_Sales DESC;
"""

        # SALES BY STATE
        if "sales by state" in q:
            return f"""
SELECT State, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY State
ORDER BY Total_Sales DESC;
"""

        # SALES BY CITY
        if "sales by city" in q:
            return f"""
SELECT City, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY City
ORDER BY Total_Sales DESC;
"""

        # SALES BY CATEGORY
        if "sales by category" in q:
            return f"""
SELECT Category, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Category
ORDER BY Total_Sales DESC;
"""
        # ======================================
        # TOTAL SALES FOR SPECIFIC SEGMENT
        # ======================================
        segment_match = re.search(r'total sales for (consumer|corporate|home office) segment', q)

        if segment_match:
            segment = segment_match.group(1).title()

            return f"""
SELECT Segment, SUM(Sales) AS Total_Sales
FROM {self.table}
WHERE Segment = '{segment}'
GROUP BY Segment;
"""
        

        # ======================================
        # WHICH SEGMENT HAS HIGHEST SALES
        # ======================================
        if "which segment has highest sales" in q or "highest sales segment" in q:
            return f"""
SELECT Segment, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Segment
ORDER BY Total_Sales DESC
LIMIT 1;
"""
    
        # SALES BY SEGMENT
        if "sales by segment" in q:
            return f"""
SELECT Segment, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Segment
ORDER BY Total_Sales DESC;
"""
        # ======================================
        # TOTAL SALES FOR SPECIFIC SEGMENT
        # ======================================
        segment_match = re.search(r'total sales for (consumer|corporate|home office) segment', q)

        if segment_match:
            segment = segment_match.group(1).title()

            return f"""
SELECT Segment, SUM(Sales) AS Total_Sales
FROM {self.table}
WHERE Segment = '{segment}'
GROUP BY Segment;
"""

        # ======================================
        # WHICH SEGMENT HAS HIGHEST SALES
        # ======================================
        if "which segment has highest sales" in q or "highest sales segment" in q:
            return f"""
SELECT Segment, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Segment
ORDER BY Total_Sales DESC
LIMIT 1;
"""
        
        # ======================================
        # TOTAL SALES FOR SPECIFIC SHIP MODE
        # ======================================
        ship_sales_match = re.search(r'total sales for (first class|second class|standard class|same day)', q)

        if ship_sales_match:
            ship_mode = ship_sales_match.group(1).title()

            return f"""
SELECT Ship_Mode, SUM(Sales) AS Total_Sales
FROM {self.table}
WHERE Ship_Mode = '{ship_mode}'
GROUP BY Ship_Mode;
"""
        
        # ======================================
        # ORDERS SHIPPED BY SHIP MODE
        # ======================================
        orders_ship_match = re.search(r'orders shipped by (first class|second class|standard class|same day)', q)

        if orders_ship_match:
            ship_mode = orders_ship_match.group(1).title()

            return f"""
SELECT Ship_Mode, COUNT(*) AS Total_Orders
FROM {self.table}
WHERE Ship_Mode = '{ship_mode}'
GROUP BY Ship_Mode;
"""

        # SALES BY SHIP MODE
        if "sales by ship mode" in q:
            return f"""
SELECT Ship_Mode, SUM(Sales) AS Total_Sales
FROM {self.table}
GROUP BY Ship_Mode
ORDER BY Total_Sales DESC;
"""

        # TOTAL SALES
        if "total sales" in q:
            return f"""
SELECT SUM(Sales) AS Total_Sales
FROM {self.table};
"""

        # COUNT ORDERS
        if "count orders" in q or "number of orders" in q:
            return f"""
SELECT COUNT(*) AS Total_Orders
FROM {self.table};
"""

        # AVG SALES
        if "avg sales" in q or "average sales" in q:
            return f"""
SELECT AVG(Sales) AS Avg_Sales
FROM {self.table};
"""

        # LIST ALL STATES
        if "list all states" in q:
            return f"""
SELECT DISTINCT State
FROM {self.table}
ORDER BY State;
"""

        # LIST ALL CITIES
        if "list all cities" in q:
            return f"""
SELECT DISTINCT City
FROM {self.table}
ORDER BY City;
"""

        # DEFAULT
        return f"""
SELECT *
FROM {self.table}
LIMIT 10;
"""
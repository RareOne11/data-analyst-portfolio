import geopandas as gpd

# Load store locations
stores = gpd.read_file('stores.geojson')
customers = gpd.read_file('customers.geojson')

# 5 km catchment buffer around each store (projected CRS for metres)
stores_proj = stores.to_crs(epsg=3857)
stores_proj['catchment'] = stores_proj.geometry.buffer(5000)

# Customers inside each catchment
joined = gpd.sjoin(customers.to_crs(epsg=3857), stores_proj.set_geometry('catchment'), predicate='within')
print(joined.groupby('store_id').size().sort_values(ascending=False))

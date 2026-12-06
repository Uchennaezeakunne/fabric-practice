# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "8d0ac08c-3428-4750-92ea-daef7b95c0f5",
# META       "default_lakehouse_name": "lh_practice",
# META       "default_lakehouse_workspace_id": "a5143028-757d-49bf-ae9c-427499c405b9",
# META       "known_lakehouses": [
# META         {
# META           "id": "8d0ac08c-3428-4750-92ea-daef7b95c0f5"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC # Welcome to your new notebook
# MAGIC # Type here in the cell editor to add code!
# MAGIC 
# MAGIC UPDATE dbo.taxitrips 
# MAGIC SET Fare = 0
# MAGIC WHERE TripID = 104;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

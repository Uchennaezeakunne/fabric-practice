# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "46e2fbb1-3834-485b-9147-a6bb30a028cd",
# META       "default_lakehouse_name": "lh_source",
# META       "default_lakehouse_workspace_id": "a5143028-757d-49bf-ae9c-427499c405b9",
# META       "known_lakehouses": [
# META         {
# META           "id": "8d0ac08c-3428-4750-92ea-daef7b95c0f5"
# META         },
# META         {
# META           "id": "46e2fbb1-3834-485b-9147-a6bb30a028cd"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC DESCRIBE HISTORY dbo.taxitrips

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM ws_fabric_practice.lh_practice.dbo.taxitrips

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC UPDATE dbo.taxitrips 
# MAGIC SET Fare = 0 
# MAGIC WHERE TripID = 104;

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC DESCRIBE HISTORY dbo.taxitrips


# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM dbo.taxitrips VERSION AS OF 0 WHERE TripID = 104

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM dbo.taxitrips WHERE TripID = 104

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC RESTORE TABLE dbo.taxitrips TO VERSION AS OF 0

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC df = spark.createDataFrame([(999, "Lagos", 3000)], ["TripID", "City", "BonusPoints"])
# MAGIC df.write.format("delta").mode("append").saveAsTable("dbo.taxitrips")

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM dbo.taxitrips

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC SELECT * FROM ws_fabric_practice.lh_source.dbo_1.taxitrips

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

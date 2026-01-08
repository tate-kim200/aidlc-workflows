# Data Engineering Terminology

## Data Pipeline Terms

### **Data Pipeline**
A series of data processing steps that extract, transform, and load (ETL) or extract, load, and transform (ELT) data from source systems to target systems.

### **ETL (Extract, Transform, Load)**
A data integration process where data is extracted from source systems, transformed according to business rules, and loaded into target systems.

### **ELT (Extract, Load, Transform)**
A modern data integration approach where data is extracted from sources, loaded into a data lake or warehouse, and then transformed using the target system's processing power.

### **Data Lake**
A centralized repository that stores structured and unstructured data at any scale, typically using object storage like Amazon S3.

### **Data Warehouse**
A central repository of integrated data from multiple sources, optimized for analytical queries and reporting.

### **Data Mart**
A subset of a data warehouse focused on a specific business area or department.

### **Batch Processing**
Processing data in large chunks or batches at scheduled intervals, typically used for historical data analysis.

### **Stream Processing**
Real-time processing of data as it arrives, enabling immediate insights and actions.

### **Data Orchestration**
The coordination and management of data workflows, typically using tools like Apache Airflow or AWS Step Functions.

### **Data Lineage**
The tracking of data flow from source to destination, including all transformations and processing steps.

### **Data Quality**
The measure of data's fitness for use, including dimensions like completeness, accuracy, consistency, and timeliness.

### **Schema Evolution**
The process of managing changes to data schemas over time while maintaining backward compatibility.

### **Data Partitioning**
The practice of dividing large datasets into smaller, more manageable pieces based on specific criteria (e.g., date, region).

### **Data Catalog**
A centralized inventory of data assets that provides metadata, schema information, and data lineage.

## Data Processing Components

### **Extractor**
A component responsible for retrieving data from source systems (databases, APIs, files, streams).

### **Transformer**
A component that applies business logic to convert raw data into the desired format and structure.

### **Loader**
A component that writes processed data to target systems (data warehouses, data lakes, databases).

### **Validator**
A component that checks data quality and ensures data meets specified criteria and business rules.

### **Scheduler**
A component that manages the timing and execution order of data pipeline tasks.

### **Monitor**
A component that tracks pipeline performance, data quality metrics, and system health.

## Data Storage Patterns

### **Landing Zone**
The initial storage area where raw data is ingested before any processing or transformation.

### **Staging Area**
A temporary storage area where data is held during processing and transformation steps.

### **Curated Zone**
The final storage area containing processed, validated, and business-ready data.

### **Archive Zone**
Long-term storage for historical data that is infrequently accessed but must be retained.

## Data Quality Dimensions

### **Completeness**
The extent to which all required data is present and no values are missing.

### **Accuracy**
The degree to which data correctly represents the real-world entities or events it describes.

### **Consistency**
The uniformity of data across different systems and over time.

### **Timeliness**
The degree to which data is up-to-date and available when needed.

### **Validity**
The extent to which data conforms to defined formats, standards, and business rules.

### **Uniqueness**
The absence of duplicate records or values in the dataset.

## Pipeline Execution Patterns

### **Sequential Processing**
Tasks are executed one after another in a specific order.

### **Parallel Processing**
Multiple tasks are executed simultaneously to improve performance.

### **Conditional Processing**
Tasks are executed based on specific conditions or business rules.

### **Retry Logic**
Automatic re-execution of failed tasks with configurable retry policies.

### **Circuit Breaker**
A pattern that prevents cascading failures by stopping execution when error thresholds are exceeded.

## Data Integration Patterns

### **Full Load**
Complete replacement of target data with source data.

### **Incremental Load**
Loading only new or changed data since the last update.

### **Delta Load**
Loading data changes (inserts, updates, deletes) to maintain data synchronization.

### **Change Data Capture (CDC)**
Real-time capture and processing of data changes from source systems.

### **Slowly Changing Dimensions (SCD)**
Techniques for handling changes to dimensional data in data warehouses.

## Monitoring and Observability

### **Data Freshness**
A metric indicating how recent the data is relative to when it was generated.

### **Pipeline Latency**
The time it takes for data to flow through the entire pipeline from source to destination.

### **Throughput**
The amount of data processed per unit of time.

### **Error Rate**
The percentage of failed processing attempts or data quality violations.

### **SLA (Service Level Agreement)**
Agreed-upon performance and availability targets for data pipeline operations.

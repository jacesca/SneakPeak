# DATA PATTERNS

## Data Pipeline & Architecture Patterns
- Batch Processing: Collects and processes data in large, scheduled chunks (like weekend laundry).
- ETL/ELT (Extract, Transform, Load/Extract, Load, Transform): Moves data from sources, transforming it (ETL) or loading it first then transforming (ELT) into a target system like a data warehouse.
- Lambda Architecture: Combines batch and stream processing for real-time and historical data.
- Kappa Architecture: Simplifies Lambda by using a single stream processing layer for both batch and real-time.
- Data Mesh / Data Lakehouse: Modern patterns for decentralized, domain-oriented data ownership (Mesh) and unified data lakes with data warehouse capabilities (Lakehouse). 


## Data Modeling & Access Patterns
- Repository Pattern: Acts as an intermediary between business logic and data sources, abstracting data access complexity.
- Data Vault: A modeling approach for agile data warehousing, focusing on auditability and flexibility.
- Dimensional Modeling: Organizes data into fact tables and dimension tables for simplified analytics (e.g., Star Schema). 

## General Software Patterns Applied to Data
- Factory Pattern: Creates different types of data-related objects (e.g., data readers, writers) without exposing creation logic.
- MVC (Model-View-Controller): Separates data (Model), presentation (View), and user input (Controller) in data-driven applications.
- State/Null Object/Singleton: Used for managing data state, handling missing data, or ensuring single instances of data managers. 

## Benefits
- Reusability: Provides proven templates for common data challenges.
- Maintainability: Creates cleaner, more structured, and easier-to-understand data systems.
- Communication: Establishes a common language for data teams.
- Scalability: Helps build systems that can grow with data volume.

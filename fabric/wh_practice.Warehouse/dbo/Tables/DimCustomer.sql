CREATE TABLE [dbo].[DimCustomer] (
    [CustomerKey]   INT           NOT NULL,
    [CustomerAltID] VARCHAR (20)  NULL,
    [CustomerName]  VARCHAR (100) NULL,
    [City]          VARCHAR (50)  NULL,
    [Region]        VARCHAR (50)  NULL
);


GO
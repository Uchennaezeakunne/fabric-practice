CREATE VIEW [dbo].[view_BerlinCustomers ] AS select [_].[CustomerKey],
    [_].[CustomerAltID],
    [_].[CustomerName],
    [_].[City]
from [wh_practice].[dbo].[DimCustomer] as [_]
where [_].[City] = 'Berlin' and [_].[City] is not null

GO
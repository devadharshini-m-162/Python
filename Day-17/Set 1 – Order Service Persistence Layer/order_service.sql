CREATE OR ALTER PROCEDURE dbo.usp_PlaceOrder
    @CustomerID INT,
    @Lines dbo.OrderLineInput READONLY,
    @OrderNumber INT OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    BEGIN TRY
        BEGIN TRANSACTION;
        IF EXISTS (SELECT 1 FROM @Lines l LEFT JOIN Products p ON p.ProductID = l.ProductID WHERE p.ProductID IS NULL OR p.UnitsInStock < l.Quantity)
            THROW 55001, 'Insufficient stock.', 1;
        INSERT INTO Orders (CustomerID, OrderDate, Status) VALUES (@CustomerID, GETDATE(), 'Pending');
        SET @OrderNumber = CONVERT(INT, SCOPE_IDENTITY());
        INSERT INTO OrderLines (OrderID, ProductID, Quantity, UnitPrice) SELECT @OrderNumber, ProductID, Quantity, UnitPrice FROM @Lines;
        UPDATE p SET UnitsInStock = p.UnitsInStock - l.Quantity FROM Products p JOIN @Lines l ON p.ProductID = l.ProductID;
        COMMIT;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK;
        THROW;
    END CATCH
END;
GO

SELECT * FROM vw_order_summary WHERE OrderID = ?;

CREATE OR ALTER PROCEDURE dbo.usp_Transfer
    @FromAccount INT,
    @ToAccount INT,
    @Amount DECIMAL(12, 2),
    @Status VARCHAR(30) OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    BEGIN TRY
        BEGIN TRANSACTION;
        UPDATE Accounts SET Balance = Balance - @Amount WHERE AccountID = @FromAccount AND Balance >= @Amount;
        IF @@ROWCOUNT <> 1 THROW 55010, 'Debit failed.', 1;
        UPDATE Accounts SET Balance = Balance + @Amount WHERE AccountID = @ToAccount;
        IF @@ROWCOUNT <> 1 THROW 55011, 'Credit failed.', 1;
        SET @Status = 'COMMITTED';
        COMMIT;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK;
        SET @Status = 'ROLLED BACK';
        THROW;
    END CATCH
END;
GO

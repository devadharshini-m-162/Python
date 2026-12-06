CREATE OR ALTER PROCEDURE dbo.usp_TransferFunds
    @SourceAccountID INT,
    @DestinationAccountID INT,
    @Amount DECIMAL(12, 2),
    @Status NVARCHAR(100) OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    BEGIN TRY
        BEGIN TRANSACTION;
        UPDATE dbo.Accounts SET Balance = Balance - @Amount WHERE AccountID = @SourceAccountID AND Balance >= @Amount;
        IF @@ROWCOUNT <> 1 THROW 56001, 'Insufficient balance or missing source account.', 1;
        UPDATE dbo.Accounts SET Balance = Balance + @Amount WHERE AccountID = @DestinationAccountID;
        IF @@ROWCOUNT <> 1 THROW 56002, 'Destination account not found.', 1;
        COMMIT TRANSACTION;
        SET @Status = 'COMMITTED';
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        SET @Status = ERROR_MESSAGE();
        THROW;
    END CATCH
END;
GO

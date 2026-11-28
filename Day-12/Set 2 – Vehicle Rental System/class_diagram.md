# Class Diagram

```mermaid
classDiagram
    class VehicleType {
        <<enumeration>>
        CAR
        BIKE
        VAN
    }

    class Vehicle {
        <<abstract>>
        -__registration_number: str
        -__mileage: float
        +registration_number: str
        +mileage: float
        +daily_rate()* float
        +late_fee(days)* float
    }

    class Car
    class Bike
    class Van

    class Customer {
        +customer_id: int
        +name: str
    }

    class Rental {
        +rental_id: int
        +days: int
        +late_days: int
        +rental_amount() float
    }

    class ReceiptPrinter {
        +print_rental(rental) None
    }

    Vehicle <|-- Car
    Vehicle <|-- Bike
    Vehicle <|-- Van
    Vehicle --> VehicleType
    Rental *-- Vehicle
    Rental *-- Customer
    ReceiptPrinter --> Rental
```

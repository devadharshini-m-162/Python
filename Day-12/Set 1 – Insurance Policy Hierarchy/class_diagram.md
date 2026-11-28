# Class Diagram

```mermaid
classDiagram
    class PolicyStatus {
        <<enumeration>>
        DRAFT
        ACTIVE
        LAPSED
        CANCELLED
    }

    class Policy {
        <<abstract>>
        -_policy_number: str
        +holder_name: str
        +status: PolicyStatus
        +policy_number: str
        +calculate_premium()* float
        +policy_type() str
    }

    class MotorPolicy {
        +vehicle_value: float
        +driver_age: int
        +calculate_premium() float
    }

    class HealthPolicy {
        +age: int
        +dependents: int
        +calculate_premium() float
    }

    class TravelPolicy {
        +trip_days: int
        +coverage_amount: float
        +calculate_premium() float
    }

    class HomePolicy {
        +property_value: float
        +calculate_premium() float
    }

    Policy <|-- MotorPolicy
    Policy <|-- HealthPolicy
    Policy <|-- TravelPolicy
    Policy <|-- HomePolicy
    Policy --> PolicyStatus
```

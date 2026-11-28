# Class Diagram

```mermaid
classDiagram
    class VisitType {
        <<enumeration>>
        OUTPATIENT
        INPATIENT
        EMERGENCY
    }

    class Patient {
        +patient_identifier: str
        +name: str
    }

    class Doctor {
        +doctor_id: str
        +name: str
        +department: str
    }

    class Visit {
        <<abstract>>
        +visit_id: str
        +patient_identifier: str
        +calculate_bill()* float
    }

    class OutPatientVisit {
        +consultation_fee: float
        +test_charge: float
        +calculate_bill() float
    }

    class InPatientVisit {
        +days_admitted: int
        +per_day_charge: float
        +calculate_bill() float
    }

    class EmergencyVisit {
        +treatment_charge: float
        +emergency_surcharge: float
        +calculate_bill() float
    }

    Visit <|-- OutPatientVisit
    Visit <|-- InPatientVisit
    Visit <|-- EmergencyVisit
    Visit --> VisitType
    Visit *-- Patient
    Visit *-- Doctor
```

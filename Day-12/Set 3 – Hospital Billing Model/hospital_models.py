from abc import ABC, abstractmethod
from enum import Enum


class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"


class Patient:
    def __init__(self, patient_identifier: str, name: str) -> None:
        self.patient_identifier: str = patient_identifier
        self.name: str = name


class Doctor:
    def __init__(self, doctor_id: str, name: str, department: str) -> None:
        self.doctor_id: str = doctor_id
        self.name: str = name
        self.department: str = department


class Visit(ABC):
    def __init__(self, visit_id: str, patient: Patient, doctor: Doctor, visit_type: VisitType) -> None:
        self.visit_id: str = visit_id
        self.patient: Patient = patient
        self.doctor: Doctor = doctor
        self.visit_type: VisitType = visit_type

    @property
    def patient_identifier(self) -> str:
        return self.patient.patient_identifier

    @abstractmethod
    def calculate_bill(self) -> float:
        pass


class OutPatientVisit(Visit):
    def __init__(self, visit_id: str, patient: Patient, doctor: Doctor, consultation_fee: float, test_charge: float) -> None:
        super().__init__(visit_id, patient, doctor, VisitType.OUTPATIENT)
        self.consultation_fee: float = consultation_fee
        self.test_charge: float = test_charge

    def calculate_bill(self) -> float:
        return self.consultation_fee + self.test_charge


class InPatientVisit(Visit):
    def __init__(self, visit_id: str, patient: Patient, doctor: Doctor, days_admitted: int, per_day_charge: float) -> None:
        super().__init__(visit_id, patient, doctor, VisitType.INPATIENT)
        self.days_admitted: int = days_admitted
        self.per_day_charge: float = per_day_charge

    def calculate_bill(self) -> float:
        return self.days_admitted * self.per_day_charge


class EmergencyVisit(Visit):
    def __init__(self, visit_id: str, patient: Patient, doctor: Doctor, treatment_charge: float, emergency_surcharge: float) -> None:
        super().__init__(visit_id, patient, doctor, VisitType.EMERGENCY)
        self.treatment_charge: float = treatment_charge
        self.emergency_surcharge: float = emergency_surcharge

    def calculate_bill(self) -> float:
        return self.treatment_charge + self.emergency_surcharge

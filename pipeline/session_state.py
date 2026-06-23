import uuid
from dataclasses import dataclass, asdict
from datetime import datetime

@dataclass
class SessionState:
    session_id: str
    query: str
    research_results: dict 
    financial_results: dict
    synthesis_results: dict
    created_at: datetime
    status: str

    @classmethod
    def new(cls, query: str):
        return cls(
            session_id = str(uuid.uuid4()),
            query = query,
            research_results={},
            financial_results={},
            synthesis_results={},
            created_at=datetime.now(),
            status="initialized"
        )
    
    def to_dict(self):
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict):
        return cls(**data)
    
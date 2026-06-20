from pydantic import BaseModel
from typing import List, Optional

class Atom3D(BaseModel):
    element: str
    x: float
    y: float
    z: float
    color: str = "#888888"
    radius: float = 0.25

class Bond3D(BaseModel):
    atom1: int
    atom2: int
    order: int = 1

class MoleculeBase(BaseModel):
    name: str
    smiles: str
    formula: str
    mw: float
    logP: float
    category: str

class MoleculeData(MoleculeBase):
    id: int
    atoms: List[Atom3D] = []
    bonds: List[Bond3D] = []

class ADMETResult(BaseModel):
    logP: float
    logS: float
    toxicity: str
    proteinBinding: float
    metabolicStability: str
    bioavailability: float
    ruleOfFive: bool
    violations: int

class SimilarMolecule(MoleculeData):
    similarity: float

class StructureInfo(BaseModel):
    id: int
    name: str
    smiles: str
    formula: str
    mw: float
    category: str
    atomCount: int
    bondCount: int
    elements: List[str]

class MoleculeReport(BaseModel):
    reportId: str
    generatedAt: str
    structure: StructureInfo
    admet: ADMETResult
    similarMolecules: List[SimilarMolecule]

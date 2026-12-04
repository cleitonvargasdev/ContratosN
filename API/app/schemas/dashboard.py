from datetime import date

from typing import Literal

from pydantic import BaseModel, Field


class DashboardChartPoint(BaseModel):
    label: str
    previsto: float = 0
    recebido: float = 0


class DashboardEndingContract(BaseModel):
    contratos_id: int
    cliente_nome: str | None = None
    data_final: date | None = None
    valor_em_aberto: float = 0
    dias_para_finalizar: int


class DashboardTodayMetrics(BaseModel):
    recebido: float = 0
    previsao_receber: float = 0
    contas_receber: int = 0
    a_pagar: float = 0
    contas_pagar: int = 0
    inadimplencia: float = 0
    contas_inadimplentes: int = 0


class DashboardValuesVisibility(BaseModel):
    recebimentos: bool = True
    inadimplencia: bool = True
    a_pagar: bool = True


class DashboardPreferenceUpdate(BaseModel):
    card: Literal["recebimentos", "inadimplencia", "a_pagar"]
    visivel: bool


class DashboardSummaryRead(BaseModel):
    pontos: list[DashboardChartPoint] = Field(default_factory=list)
    contratos_finalizando: list[DashboardEndingContract] = Field(default_factory=list)
    total_contratos_finalizando: int = 0
    hoje: DashboardTodayMetrics = Field(default_factory=DashboardTodayMetrics)
    valores_visiveis: DashboardValuesVisibility = Field(default_factory=DashboardValuesVisibility)

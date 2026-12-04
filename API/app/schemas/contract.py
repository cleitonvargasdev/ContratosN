from datetime import date, datetime

from pydantic import BaseModel, ConfigDict

from app.schemas.pagination import PaginatedResponse, PaginationParams


class ContractBase(BaseModel):
    data_lancto: datetime | None = None
    data_contrato: datetime | None = None
    cliente_id: int | None = None
    plano_id: int | None = None
    qtde_dias: int | None = None
    percent_juros: float | None = None
    valor_empretismo: float | None = None
    data_final: datetime | None = None
    valor_final: float | None = None
    quitado: bool | None = None
    obs: str | None = None
    valor_parcela: float | None = None
    user_add: int | None = None
    contrato_status: int
    negociacao_id: int | None = None
    usuario_id_vendedor: int | None = None
    comissao_percentual: float | None = None
    valor_comissao_previsto: float | None = None
    valor_comissao_apurada: float | None = None
    regra_comissao_id: int | None = None
    regra_juros_id: int | None = None
    pagar_comissao_venda: bool = False
    pagar_comissao_cobranca: bool = False
    aluguel: bool = False
    recorrencia: bool = False
    cobranca_segunda: bool = True
    cobranca_terca: bool = True
    cobranca_quarta: bool = True
    cobranca_quinta: bool = True
    cobranca_sexta: bool = True
    cobranca_sabado: bool = False
    cobranca_domingo: bool = False
    cobranca_feriado: bool = False
    cobranca_mensal: bool = False
    cobranca_quinzenal: bool = False


class ContractCreate(ContractBase):
    contratos_id: int


class ContractUpdate(ContractBase):
    pass


class ContractRead(ContractBase):
    contratos_id: int
    conta_pagar_id: int | None = None
    cliente_nome: str | None = None
    cliente_telefone: str | None = None
    cobrador_nome: str | None = None
    valor_recebido: float = 0
    valor_em_aberto: float = 0
    valor_em_atraso: float = 0

    model_config = ConfigDict(from_attributes=True)


class ContractListParams(PaginationParams):
    contratos_id: int | None = None
    cliente_nome: str | None = None
    cobrador_nome: str | None = None
    quitado: bool | None = None
    data_final_inicial: date | None = None
    data_final_final: date | None = None


class BatchReceiptContractSearchParams(PaginationParams):
    query: str | None = None


class BatchReceiptContractSearchContractGroup(BaseModel):
    contract_key: str
    contratos_id: int
    comodato: bool = False
    valor_parcela: float | None = None


class BatchReceiptContractSearchClientGroup(BaseModel):
    client_key: str
    cliente_id: int | None = None
    cliente_nome: str | None = None
    cliente_cpf_cnpj: str | None = None
    contract_count: int = 0
    contracts: list[BatchReceiptContractSearchContractGroup] = []


class BatchReceiptContractSearchResponse(PaginatedResponse[BatchReceiptContractSearchClientGroup]):
    model_config = ConfigDict()


class ContractListResponse(PaginatedResponse[ContractRead]):
    model_config = ConfigDict()


class ContractWhatsAppDocumentSendResponse(BaseModel):
    success: bool
    message: str
    chatid: str
    contract_id: int
    document_url: str

import { apiFetch } from '@/services/http'

export type DashboardGrouping = 'dia' | 'ano'
export interface DashboardChartPoint { label: string; previsto: number; recebido: number }
export interface DashboardEndingContract { contratos_id: number; cliente_nome: string | null; data_final: string | null; valor_em_aberto: number; dias_para_finalizar: number }
export interface DashboardTodayMetrics { recebido: number; previsao_receber: number; contas_receber: number; a_pagar: number; contas_pagar: number; inadimplencia: number; contas_inadimplentes: number }
export interface DashboardValuesVisibility { recebimentos: boolean; inadimplencia: boolean; a_pagar: boolean }
export interface DashboardSummary { pontos: DashboardChartPoint[]; contratos_finalizando: DashboardEndingContract[]; total_contratos_finalizando: number; hoje: DashboardTodayMetrics; valores_visiveis: DashboardValuesVisibility }

export function getDashboardSummary(grouping: DashboardGrouping, reference: string, endingDays: number): Promise<DashboardSummary> {
  const params = new URLSearchParams({ agrupamento: grouping, referencia: reference, dias_finalizacao: String(endingDays) })
  return apiFetch<DashboardSummary>(`/dashboard/resumo?${params}`)
}

export function updateDashboardValueVisibility(card: keyof DashboardValuesVisibility, visivel: boolean): Promise<DashboardSummary> {
  return apiFetch<DashboardSummary>('/dashboard/preferencias', {
    method: 'PATCH',
    body: JSON.stringify({ card, visivel }),
  })
}

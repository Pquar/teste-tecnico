export interface RevenueCycle {
  id: number;
  patient_id: string;
  payer: string;
  procedure_code: string;
  amount: number;
  stage: StageEnum;
  claim_status: ClaimStatusEnum;
  due_date: string;
  paid_date?: string | null;
  notes?: string | null;
  created_at: string;
  updated_at: string;
  created_by?: string | null;
  updated_by?: string | null;
  original_amount?: number | null;
  invoice_number?: string | null;
}

export enum StageEnum {
  PRE_AUTH = "PRE_AUTH",
  ATTENDANCE = "ATTENDANCE", 
  BILLING = "BILLING",
  ADJUDICATION = "ADJUDICATION",
  PAYMENT = "PAYMENT"
}

export enum ClaimStatusEnum {
  OPEN = "OPEN",
  DENIED = "DENIED",
  APPROVED = "APPROVED",
  PAID = "PAID",
  CANCELLED = "CANCELLED"
}

export interface CreateRevenueCycleDTO {
  patient_id: string;
  payer: string;
  procedure_code: string;
  amount: number;
  stage?: StageEnum;
  claim_status?: ClaimStatusEnum;
  due_date: string;
  paid_date?: string | null;
  notes?: string | null;
  original_amount?: number | null;
  invoice_number?: string | null;
}

export interface UpdateRevenueCycleDTO extends Partial<CreateRevenueCycleDTO> {
  id: number;
}

export const STAGE_LABELS: Record<StageEnum, string> = {
  [StageEnum.PRE_AUTH]: "Pré-autorização",
  [StageEnum.ATTENDANCE]: "Atendimento",
  [StageEnum.BILLING]: "Faturamento",
  [StageEnum.ADJUDICATION]: "Adjudicação",
  [StageEnum.PAYMENT]: "Pagamento"
};

export const STATUS_LABELS: Record<ClaimStatusEnum, string> = {
  [ClaimStatusEnum.OPEN]: "Aberto",
  [ClaimStatusEnum.DENIED]: "Negado",
  [ClaimStatusEnum.APPROVED]: "Aprovado",
  [ClaimStatusEnum.PAID]: "Pago",
  [ClaimStatusEnum.CANCELLED]: "Cancelado"
};

export const STATUS_COLORS: Record<ClaimStatusEnum, string> = {
  [ClaimStatusEnum.OPEN]: "#3b82f6",
  [ClaimStatusEnum.DENIED]: "#ef4444",
  [ClaimStatusEnum.APPROVED]: "#10b981",
  [ClaimStatusEnum.PAID]: "#059669",
  [ClaimStatusEnum.CANCELLED]: "#6b7280"
};

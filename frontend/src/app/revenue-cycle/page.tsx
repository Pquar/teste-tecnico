"use client";

import { useState, useEffect } from "react";
import { useSession } from "next-auth/react";
import { useRouter } from "next/navigation";
import { Header, Input, Button } from "@/components/ui";
import { RevenueCycleService } from "@/services/revenue-cycle.service";
import {
  RevenueCycle,
  CreateRevenueCycleDTO,
  StageEnum,
  ClaimStatusEnum,
  STAGE_LABELS,
  STATUS_LABELS,
  STATUS_COLORS
} from "@/types/revenue-cycle";
import {
  PageContainer,
  MainContainer,
  ContentCard,
  Header as PageHeader,
  Title,
  SearchContainer,
  Table,
  TableHead,
  TableHeader,
  TableBody,
  TableRow,
  TableCell,
  StatusBadge,
  ActionButton,
  ModalOverlay,
  ModalContent,
  ModalHeader,
  ModalTitle,
  CloseButton,
  FormGrid,
  FormGroup,
  Label,
  Select,
  TextArea,
  ButtonGroup,
  Pagination,
  PageButton,
  LoadingContainer,
  ErrorMessage
} from "./page.styles";

export default function RevenueCyclePage() {
  const { data: session, status } = useSession();
  const router = useRouter();
  
  // Estados principais
  const [data, setData] = useState<RevenueCycle[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [search, setSearch] = useState("");
  const [page, setPage] = useState(1);
  const [total, setTotal] = useState(0);
  const [limit] = useState(10);
  
  // Estados do modal
  const [showModal, setShowModal] = useState(false);
  const [editingItem, setEditingItem] = useState<RevenueCycle | null>(null);
  const [formData, setFormData] = useState<CreateRevenueCycleDTO>({
    patient_id: "",
    payer: "",
    procedure_code: "",
    amount: 0,
    stage: StageEnum.PRE_AUTH,
    claim_status: ClaimStatusEnum.OPEN,
    due_date: "",
    notes: ""
  });

  // Verificar autenticação - só redireciona se o status for "unauthenticated"
  useEffect(() => {
    if (status === "unauthenticated") {
      router.push("/login");
    }
  }, [status, router]);

  // Carregar dados
  useEffect(() => {
    let isMounted = true;
    
    const loadData = async () => {
      if (!session?.accessToken) return;
      
      try {
        setLoading(true);
        setError(null);
        const result = await RevenueCycleService.getAll(
          session.accessToken,
          page,
          limit,
          search || undefined
        );
        
        if (isMounted) {
          setData(result.data || []);
          setTotal(result.total || 0);
        }
      } catch (err) {
        if (isMounted) {
          setError(err instanceof Error ? err.message : "Erro ao carregar dados");
          setData([]);
        }
      } finally {
        if (isMounted) {
          setLoading(false);
        }
      }
    };

    loadData();
    
    return () => {
      isMounted = false;
    };
  }, [session?.accessToken, page, search, limit]);

  // Função para recarregar dados
  const reloadData = async () => {
    if (!session?.accessToken) return;
    
    try {
      setLoading(true);
      setError(null);
      const result = await RevenueCycleService.getAll(
        session.accessToken,
        page,
        limit,
        search || undefined
      );
      setData(result.data || []);
      setTotal(result.total || 0);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erro ao carregar dados");
      setData([]);
    } finally {
      setLoading(false);
    }
  };

  // Manipuladores de eventos
  const handleSearch = (value: string) => {
    setSearch(value);
    setPage(1);
  };

  const handleAdd = () => {
    setEditingItem(null);
    setFormData({
      patient_id: "",
      payer: "",
      procedure_code: "",
      amount: 0,
      stage: StageEnum.PRE_AUTH,
      claim_status: ClaimStatusEnum.OPEN,
      due_date: "",
      notes: ""
    });
    setShowModal(true);
  };

  const handleEdit = (item: RevenueCycle) => {
    setEditingItem(item);
    setFormData({
      patient_id: item.patient_id,
      payer: item.payer,
      procedure_code: item.procedure_code,
      amount: item.amount,
      stage: item.stage,
      claim_status: item.claim_status,
      due_date: item.due_date,
      paid_date: item.paid_date,
      notes: item.notes || "",
      original_amount: item.original_amount,
      invoice_number: item.invoice_number
    });
    setShowModal(true);
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!session?.accessToken) return;

    try {
      setLoading(true);
      
      if (editingItem) {
        await RevenueCycleService.update(
          session.accessToken,
          editingItem.id,
          formData
        );
      } else {
        await RevenueCycleService.create(session.accessToken, formData);
      }
      
      setShowModal(false);
      await reloadData();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erro ao salvar");
    } finally {
      setLoading(false);
    }
  };

  const handleStageUpdate = async (id: number, newStage: StageEnum) => {
    if (!session?.accessToken) return;

    try {
      await RevenueCycleService.update(session.accessToken, id, { stage: newStage });
      await reloadData();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erro ao atualizar etapa");
    }
  };

  const formatCurrency = (value: number) => {
    return new Intl.NumberFormat('pt-BR', {
      style: 'currency',
      currency: 'BRL'
    }).format(value);
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('pt-BR');
  };

  // Aguarda o carregamento da sessão
  if (status === "loading") {
    return (
      <PageContainer>
        <Header title="Revenue Cycle" subtitle="Gestão de Atendimentos" />
        <LoadingContainer>Carregando autenticação...</LoadingContainer>
      </PageContainer>
    );
  }

  // Se não há sessão e não está carregando, o useEffect já redirecionou
  if (!session) {
    return null;
  }

  return (
    <PageContainer>
      <Header title="Revenue Cycle" subtitle="Gestão de Atendimentos" />
      
      <MainContainer>
        <ContentCard>
          <PageHeader>
            <Title>Atendimentos de Convênios</Title>
            <SearchContainer>
              <Input
                placeholder="Pesquisar por paciente, convênio..."
                value={search}
                onChange={(e) => handleSearch(e.target.value)}
                style={{ width: '100%' }}
              />
              <Button
                variant="primary"
                onClick={handleAdd}
                style={{ width: 'auto', whiteSpace: 'nowrap' }}
              >
                Novo Atendimento
              </Button>
            </SearchContainer>
          </PageHeader>

          {error && <ErrorMessage>{error}</ErrorMessage>}

          {loading ? (
            <LoadingContainer>Carregando...</LoadingContainer>
          ) : (
            <>
              <Table>
                <TableHead>
                  <TableRow>
                    <TableHeader>Paciente</TableHeader>
                    <TableHeader>Convênio</TableHeader>
                    <TableHeader>Procedimento</TableHeader>
                    <TableHeader>Valor</TableHeader>
                    <TableHeader>Etapa</TableHeader>
                    <TableHeader>Status</TableHeader>
                    <TableHeader>Vencimento</TableHeader>
                    <TableHeader>Ações</TableHeader>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {(data || []).map((item) => (
                    <TableRow key={item.id}>
                      <TableCell>{item.patient_id}</TableCell>
                      <TableCell>{item.payer}</TableCell>
                      <TableCell>{item.procedure_code}</TableCell>
                      <TableCell>{formatCurrency(item.amount)}</TableCell>
                      <TableCell>
                        <Select
                          value={item.stage}
                          onChange={(e) => handleStageUpdate(item.id, e.target.value as StageEnum)}
                          style={{ fontSize: '0.75rem', padding: '0.25rem' }}
                        >
                          {Object.values(StageEnum).map((stage) => (
                            <option key={stage} value={stage}>
                              {STAGE_LABELS[stage]}
                            </option>
                          ))}
                        </Select>
                      </TableCell>
                      <TableCell>
                        <StatusBadge color={STATUS_COLORS[item.claim_status]}>
                          {STATUS_LABELS[item.claim_status]}
                        </StatusBadge>
                      </TableCell>
                      <TableCell>{formatDate(item.due_date)}</TableCell>
                      <TableCell>
                        <ActionButton onClick={() => handleEdit(item)}>
                          Editar
                        </ActionButton>
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>

              <Pagination>
                <PageButton
                  onClick={() => setPage(p => Math.max(1, p - 1))}
                  disabled={page === 1}
                >
                  Anterior
                </PageButton>
                <span>
                  Página {page} de {Math.ceil(total / limit)}
                </span>
                <PageButton
                  onClick={() => setPage(p => p + 1)}
                  disabled={page >= Math.ceil(total / limit)}
                >
                  Próxima
                </PageButton>
              </Pagination>
            </>
          )}
        </ContentCard>
      </MainContainer>

      {/* Modal de Edição/Criação */}
      {showModal && (
        <ModalOverlay onClick={() => setShowModal(false)}>
          <ModalContent onClick={(e) => e.stopPropagation()}>
            <ModalHeader>
              <ModalTitle>
                {editingItem ? "Editar Atendimento" : "Novo Atendimento"}
              </ModalTitle>
              <CloseButton onClick={() => setShowModal(false)}>×</CloseButton>
            </ModalHeader>

            <form onSubmit={handleSubmit}>
              <FormGrid>
                <FormGroup>
                  <Label>ID do Paciente *</Label>
                  <Input
                    value={formData.patient_id}
                    onChange={(e) => setFormData({...formData, patient_id: e.target.value})}
                    required
                  />
                </FormGroup>

                <FormGroup>
                  <Label>Convênio *</Label>
                  <Input
                    value={formData.payer}
                    onChange={(e) => setFormData({...formData, payer: e.target.value})}
                    required
                  />
                </FormGroup>

                <FormGroup>
                  <Label>Código do Procedimento *</Label>
                  <Input
                    value={formData.procedure_code}
                    onChange={(e) => setFormData({...formData, procedure_code: e.target.value})}
                    required
                  />
                </FormGroup>

                <FormGroup>
                  <Label>Valor *</Label>
                  <Input
                    type="number"
                    step="0.01"
                    value={formData.amount}
                    onChange={(e) => setFormData({...formData, amount: parseFloat(e.target.value)})}
                    required
                  />
                </FormGroup>

                <FormGroup>
                  <Label>Etapa</Label>
                  <Select
                    value={formData.stage}
                    onChange={(e) => setFormData({...formData, stage: e.target.value as StageEnum})}
                  >
                    {Object.values(StageEnum).map((stage) => (
                      <option key={stage} value={stage}>
                        {STAGE_LABELS[stage]}
                      </option>
                    ))}
                  </Select>
                </FormGroup>

                <FormGroup>
                  <Label>Status</Label>
                  <Select
                    value={formData.claim_status}
                    onChange={(e) => setFormData({...formData, claim_status: e.target.value as ClaimStatusEnum})}
                  >
                    {Object.values(ClaimStatusEnum).map((status) => (
                      <option key={status} value={status}>
                        {STATUS_LABELS[status]}
                      </option>
                    ))}
                  </Select>
                </FormGroup>

                <FormGroup>
                  <Label>Data de Vencimento *</Label>
                  <Input
                    type="date"
                    value={formData.due_date}
                    onChange={(e) => setFormData({...formData, due_date: e.target.value})}
                    required
                  />
                </FormGroup>

                <FormGroup>
                  <Label>Data de Pagamento</Label>
                  <Input
                    type="date"
                    value={formData.paid_date || ""}
                    onChange={(e) => setFormData({...formData, paid_date: e.target.value || null})}
                  />
                </FormGroup>
              </FormGrid>

              <FormGroup>
                <Label>Observações</Label>
                <TextArea
                  value={formData.notes || ""}
                  onChange={(e) => setFormData({...formData, notes: e.target.value})}
                  placeholder="Observações sobre o atendimento..."
                />
              </FormGroup>

              <ButtonGroup>
                <Button
                  type="button"
                  variant="secondary"
                  onClick={() => setShowModal(false)}
                  style={{ width: 'auto' }}
                >
                  Cancelar
                </Button>
                <Button
                  type="submit"
                  variant="primary"
                  loading={loading}
                  style={{ width: 'auto' }}
                >
                  {editingItem ? "Atualizar" : "Criar"}
                </Button>
              </ButtonGroup>
            </form>
          </ModalContent>
        </ModalOverlay>
      )}
    </PageContainer>
  );
}

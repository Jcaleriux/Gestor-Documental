import { useMemo, useState } from 'react';
import { useDashboard } from '../hooks/useDashboard.js';
import { useExploradorDocumentos } from '../hooks/useExploradorDocumentos.js';
import { useDashboardViewModel } from '../hooks/dashboard/useDashboardViewModel.js';
import LoadingState from './common/LoadingState.jsx';
import DashboardMetricCard from './dashboard/DashboardMetricCard.jsx';
import DashboardRecentDocumentsSection from './dashboard/DashboardRecentDocumentsSection.jsx';
import DashboardCurrencyTotalsSection from './dashboard/DashboardCurrencyTotalsSection.jsx';
import ExploradorResumen from './explorador/ExploradorResumen.jsx';
import { getAvailableCurrencies } from './explorador/exploradorDocumentosView.js';
import { LOADING_LABELS } from '../utils/uiLabels.js';

const EMPTY_EXPLORER_FILTERS = Object.freeze({
  busqueda: '',
  estado: '',
  moneda: '',
  proveedor: '',
  centroCosto: '',
  fechaDesde: '',
  fechaHasta: '',
});

function Dashboard({
  sociedadId,
  selectedSociedadName = '',
  authUser = null,
  userPermissions = [],
}) {
  const [chartCurrency, setChartCurrency] = useState('CRC');
  const { stats, workQueue, recentDocs, loading, error, refetch } = useDashboard({ sociedadId });
  const {
    resumen: documentInsights,
    loading: insightsLoading,
    error: insightsError,
    refetch: refetchInsights,
  } = useExploradorDocumentos({
    sociedadId,
    filters: EMPTY_EXPLORER_FILTERS,
    page: 1,
    pageSize: 1,
  });
  const {
    cards,
    currencySummary,
    visibleRecentDocs,
    visibleSociedadName,
  } = useDashboardViewModel({
    stats,
    workQueue,
    recentDocs,
    authUser,
    userPermissions,
    selectedSociedadName,
  });
  const insightCurrencies = useMemo(
    () => getAvailableCurrencies(documentInsights),
    [documentInsights],
  );
  const visibleChartCurrency = insightCurrencies.includes(chartCurrency)
    ? chartCurrency
    : (insightCurrencies[0] || chartCurrency);

  if (!sociedadId) {
    return <p>Seleccione una sociedad para ver el dashboard.</p>;
  }

  if (loading) {
    return <LoadingState label={LOADING_LABELS.dashboard} />;
  }

  return (
    <div className="container-fluid">
      {error && (
        <div className="alert alert-warning d-flex flex-wrap align-items-center justify-content-between gap-3 mb-4" role="alert">
          <span>{error}</span>
          <button type="button" className="btn btn-sm btn-outline-secondary" onClick={refetch}>
            Reintentar
          </button>
        </div>
      )}

      <div className="dashboard-hero mb-4">
        <div>
          <div className="dashboard-eyebrow">Vista general</div>
          <h2 className="fw-bold mb-1">Dashboard</h2>
          <div className="text-muted">
            Resumen operativo comun para facturas y pagos.
            {visibleSociedadName ? ` Sociedad actual: ${visibleSociedadName}.` : ''}
          </div>
        </div>
        {visibleSociedadName && (
          <div className="dashboard-chip-list dashboard-hero-meta">
            <span className="dashboard-chip dashboard-chip-subtle">{visibleSociedadName}</span>
          </div>
        )}
      </div>

      <div className="row g-3 mb-4">
        {cards.map((card) => (
          <div className="col-12 col-md-6 col-xl-3" key={card.title}>
            <DashboardMetricCard card={card} />
          </div>
        ))}
      </div>

      <section className="dashboard-insights mb-4" aria-labelledby="dashboard-insights-title">
        <div className="dashboard-section-heading">
          <div>
            <div className="dashboard-eyebrow">Análisis documental</div>
            <h3 id="dashboard-insights-title">Tendencias y distribución</h3>
            <p>Evolución, proveedores y estados de la sociedad seleccionada.</p>
          </div>
        </div>

        {insightsError && (
          <div className="alert alert-warning d-flex flex-wrap align-items-center justify-content-between gap-3" role="alert">
            <span>{insightsError}</span>
            <button type="button" className="btn btn-sm btn-outline-secondary" onClick={refetchInsights}>
              Reintentar gráficos
            </button>
          </div>
        )}

        {insightsLoading && documentInsights.totalDocumentos === 0 ? (
          <LoadingState label="Cargando gráficos documentales..." />
        ) : (
          <ExploradorResumen
            resumen={documentInsights}
            currency={visibleChartCurrency}
            onCurrencyChange={setChartCurrency}
          />
        )}
      </section>

      <div className="row g-3">
        <div className="col-12 col-xl-7 d-flex flex-column gap-3">
          <DashboardRecentDocumentsSection recentDocs={visibleRecentDocs} />
        </div>

        <div className="col-12 col-xl-5 d-flex flex-column gap-3">
          <DashboardCurrencyTotalsSection currencySummary={currencySummary} />
        </div>
      </div>
    </div>
  );
}

export default Dashboard;

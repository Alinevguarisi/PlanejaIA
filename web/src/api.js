const API_BASE = '/api/v1';

export async function simularCompleta(payload) {
  const res = await fetch(`${API_BASE}/simulacao/completa`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(Array.isArray(err.detail) ? err.detail.join(' ') : err.detail || 'Erro na simulação');
  }
  return res.json();
}

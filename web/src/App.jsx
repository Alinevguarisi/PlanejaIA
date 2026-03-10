import { useState } from 'react'
import { simularCompleta } from './api'
import SimulacaoForm from './components/SimulacaoForm'
import Dashboard from './components/Dashboard'
import Layout from './components/Layout'

function App() {
  const [resultado, setResultado] = useState(null)
  const [payload, setPayload] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  async function handleSimular(formPayload) {
    setError(null)
    setLoading(true)
    try {
      const data = await simularCompleta(formPayload)
      setResultado(data)
      setPayload(formPayload)
    } catch (e) {
      setError(e.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Layout>
      <div className="max-w-6xl mx-auto px-4 py-8 space-y-10">
        <header className="text-center">
          <h1 className="text-2xl md:text-3xl font-semibold text-text-primary">PlanejaIA</h1>
          <p className="text-text-secondary mt-1">Seu plano financeiro em um só lugar</p>
        </header>

        <SimulacaoForm onSubmit={handleSimular} loading={loading} error={error} />

        {resultado && (
          <Dashboard resultado={resultado} payload={payload} onNovaSimulacao={() => setResultado(null)} />
        )}
      </div>
    </Layout>
  )
}

export default App

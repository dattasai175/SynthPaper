import { useState, useEffect } from 'react'
import { ResearchForm } from './components/ResearchForm'
import { ProgressTracker } from './components/ProgressTracker'
import { LogStream } from './components/LogStream'
import { ReportViewer } from './components/ReportViewer'
import { DownloadButtons } from './components/DownloadButtons'
import { api, type SessionStatus } from './lib/api'
import ReconnectingWebSocket from 'reconnecting-websocket'
import confetti from 'canvas-confetti'

function App() {
  const [sessionId, setSessionId] = useState<string | null>(null)
  const [status, setStatus] = useState<SessionStatus | null>(null)
  const [results, setResults] = useState<any>(null)

  useEffect(() => {
    if (sessionId) {
      // Connect WebSocket
      const wsUrl = `ws://localhost:8000/ws/${sessionId}`
      const websocket = new ReconnectingWebSocket(wsUrl)
      
      websocket.onmessage = (event) => {
        const data = JSON.parse(event.data)
        if (data.type === 'update') {
          setStatus((prev) => ({
            ...prev!,
            current_step: data.step,
            progress: data.progress,
            results: { ...prev?.results, ...data.data },
          }))
        }
      }

      // WebSocket connection stored in closure

      // Poll for status updates
      const interval = setInterval(async () => {
        try {
          const newStatus = await api.getStatus(sessionId)
          setStatus(newStatus)

          if (newStatus.status === 'completed') {
            const researchResults = await api.getResults(sessionId)
            setResults(researchResults)
            clearInterval(interval)
            websocket.close()
            
            // Celebrate!
            confetti({
              particleCount: 100,
              spread: 70,
              origin: { y: 0.6 },
            })
          } else if (newStatus.status === 'error') {
            clearInterval(interval)
            websocket.close()
          }
        } catch (error) {
          console.error('Error fetching status:', error)
        }
      }, 2000)

      return () => {
        clearInterval(interval)
        websocket.close()
      }
    }
  }, [sessionId])

  const handleStartResearch = async (domain: string, ideaIndex?: number) => {
    try {
      const response = await api.startResearch({
        domain,
        idea_index: ideaIndex,
      })
      setSessionId(response.session_id)
    } catch (error) {
      console.error('Error starting research:', error)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 dark:from-slate-950 dark:via-purple-950 dark:to-slate-950">
      <div className="container mx-auto px-4 py-8">
        <header className="text-center mb-12">
          <h1 className="text-5xl font-bold text-white mb-4 bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">
            🚀 SynthPaper
          </h1>
          <p className="text-xl text-slate-300">
            Generate novel research ideas, perform literature reviews, and draft papers autonomously
          </p>
        </header>

        {!sessionId ? (
          <ResearchForm onStart={handleStartResearch} />
        ) : (
          <div className="space-y-6">
            {status && (
              <>
                <ProgressTracker status={status} />
                <LogStream status={status} />
              </>
            )}
            {results && (
              <>
                <ReportViewer results={results} />
                <DownloadButtons sessionId={sessionId} artifacts={results.artifacts} />
              </>
            )}
          </div>
        )}
      </div>
    </div>
  )
}

export default App


import { Terminal } from 'lucide-react'
import { useEffect, useRef } from 'react'
import type { SessionStatus } from '../lib/api'

interface LogStreamProps {
  status: SessionStatus
}

export function LogStream({ status }: LogStreamProps) {
  const logRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (logRef.current) {
      logRef.current.scrollTop = logRef.current.scrollHeight
    }
  }, [status.current_step])

  const logs = [
    { time: new Date().toLocaleTimeString(), message: status.current_step || 'Initializing...' },
  ]

  return (
    <div className="bg-white/10 dark:bg-slate-800/50 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
      <div className="flex items-center gap-2 mb-4">
        <Terminal className="w-5 h-5 text-blue-400" />
        <h3 className="text-lg font-bold text-white">Activity Log</h3>
      </div>
      <div
        ref={logRef}
        className="bg-slate-900 rounded-lg p-4 font-mono text-sm text-green-400 h-48 overflow-y-auto"
      >
        {logs.map((log, index) => (
          <div key={index} className="mb-1">
            <span className="text-slate-500">[{log.time}]</span>{' '}
            <span>{log.message}</span>
          </div>
        ))}
      </div>
    </div>
  )
}




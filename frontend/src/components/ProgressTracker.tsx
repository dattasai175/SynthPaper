import { CheckCircle2, Circle, Loader2 } from 'lucide-react'
import type { SessionStatus } from '../lib/api'

interface ProgressTrackerProps {
  status: SessionStatus
}

const steps = [
  { id: 1, name: 'Generate Ideas', key: 'ideas' },
  { id: 2, name: 'Select Best Idea', key: 'select' },
  { id: 3, name: 'Literature Review', key: 'review' },
  { id: 4, name: 'Gap Analysis', key: 'gaps' },
  { id: 5, name: 'Design Experiment', key: 'experiment' },
  { id: 6, name: 'Draft Paper', key: 'paper' },
  { id: 7, name: 'Generate Report', key: 'report' },
]

export function ProgressTracker({ status }: ProgressTrackerProps) {
  const progress = status.progress || 0
  const currentStepIndex = Math.floor(progress * steps.length)

  return (
    <div className="bg-white/10 dark:bg-slate-800/50 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
      <div className="mb-6">
        <h3 className="text-xl font-bold text-white mb-2">Research Progress</h3>
        <div className="flex items-center gap-2">
          <div className="flex-1 h-2 bg-slate-700 rounded-full overflow-hidden">
            <div
              className="h-full bg-gradient-to-r from-blue-500 to-purple-500 transition-all duration-500 ease-out"
              style={{ width: `${progress * 100}%` }}
            />
          </div>
          <span className="text-sm font-semibold text-slate-300 w-16 text-right">
            {Math.round(progress * 100)}%
          </span>
        </div>
      </div>

      <div className="space-y-4">
        {steps.map((step, index) => {
          const isCompleted = index < currentStepIndex
          const isCurrent = index === currentStepIndex

          return (
            <div key={step.id} className="flex items-center gap-4">
              <div className="flex-shrink-0">
                {isCompleted ? (
                  <CheckCircle2 className="w-6 h-6 text-green-400" />
                ) : isCurrent ? (
                  <Loader2 className="w-6 h-6 text-blue-400 animate-spin" />
                ) : (
                  <Circle className="w-6 h-6 text-slate-500" />
                )}
              </div>
              <div className="flex-1">
                <div
                  className={`text-sm font-medium ${
                    isCompleted
                      ? 'text-green-400'
                      : isCurrent
                      ? 'text-blue-400'
                      : 'text-slate-400'
                  }`}
                >
                  {step.name}
                </div>
                {isCurrent && status.current_step && (
                  <div className="text-xs text-slate-400 mt-1">{status.current_step}</div>
                )}
              </div>
            </div>
          )
        })}
      </div>

      {status.error && (
        <div className="mt-4 p-3 bg-red-500/20 border border-red-500/50 rounded-lg">
          <p className="text-sm text-red-400">Error: {status.error}</p>
        </div>
      )}
    </div>
  )
}




import { useState } from 'react'
import { Search, Sparkles } from 'lucide-react'

interface ResearchFormProps {
  onStart: (domain: string, ideaIndex?: number) => void
}

export function ResearchForm({ onStart }: ResearchFormProps) {
  const [domain, setDomain] = useState('')
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!domain.trim()) return

    setLoading(true)
    try {
      await onStart(domain.trim())
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="bg-white/10 dark:bg-slate-800/50 backdrop-blur-lg rounded-2xl shadow-2xl p-8 border border-white/20">
        <div className="flex items-center gap-3 mb-6">
          <div className="p-3 bg-gradient-to-br from-blue-500 to-purple-500 rounded-lg">
            <Sparkles className="w-6 h-6 text-white" />
          </div>
          <h2 className="text-2xl font-bold text-white">Start Your Research</h2>
        </div>

        <form onSubmit={handleSubmit} className="space-y-6">
          <div>
            <label htmlFor="domain" className="block text-sm font-medium text-slate-300 mb-2">
              Research Domain
            </label>
            <div className="relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-slate-400" />
              <input
                id="domain"
                type="text"
                value={domain}
                onChange={(e) => setDomain(e.target.value)}
                placeholder="e.g., sustainable aviation fuel, quantum battery materials, urban heat island mitigation"
                className="w-full pl-10 pr-4 py-3 bg-slate-800/50 border border-slate-700 rounded-lg text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                disabled={loading}
              />
            </div>
            <p className="mt-2 text-sm text-slate-400">
              Enter a research domain to generate novel ideas and perform an automated literature review
            </p>
          </div>

          <button
            type="submit"
            disabled={!domain.trim() || loading}
            className="w-full py-3 px-6 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:ring-offset-slate-900 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 transform hover:scale-105"
          >
            {loading ? (
              <span className="flex items-center justify-center gap-2">
                <svg className="animate-spin h-5 w-5" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                </svg>
                Starting Research...
              </span>
            ) : (
              'Start Research'
            )}
          </button>
        </form>

        <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="text-center p-4 bg-slate-800/30 rounded-lg">
            <div className="text-2xl font-bold text-blue-400">5-10</div>
            <div className="text-sm text-slate-300">Novel Ideas</div>
          </div>
          <div className="text-center p-4 bg-slate-800/30 rounded-lg">
            <div className="text-2xl font-bold text-purple-400">15-20</div>
            <div className="text-sm text-slate-300">Papers Reviewed</div>
          </div>
          <div className="text-center p-4 bg-slate-800/30 rounded-lg">
            <div className="text-2xl font-bold text-green-400">100%</div>
            <div className="text-sm text-slate-300">Autonomous</div>
          </div>
        </div>
      </div>
    </div>
  )
}




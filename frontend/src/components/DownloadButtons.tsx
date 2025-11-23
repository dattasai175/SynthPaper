import { FileText, FileCode, Package } from 'lucide-react'

interface DownloadButtonsProps {
  sessionId: string
  artifacts: any
}

export function DownloadButtons({ sessionId, artifacts }: DownloadButtonsProps) {
  const downloadFile = async (filename: string) => {
    try {
      const response = await fetch(`/api/v1/research/download/${sessionId}/${filename}`)
      if (response.ok) {
        const blob = await response.blob()
        const url = window.URL.createObjectURL(blob)
        const a = document.createElement('a')
        a.href = url
        a.download = filename
        document.body.appendChild(a)
        a.click()
        window.URL.revokeObjectURL(url)
        document.body.removeChild(a)
      }
    } catch (error) {
      console.error('Error downloading file:', error)
    }
  }

  return (
    <div className="bg-white/10 dark:bg-slate-800/50 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
      <h3 className="text-xl font-bold text-white mb-4">Download Artifacts</h3>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {artifacts?.markdown && (
          <button
            onClick={() => downloadFile('report.md')}
            className="flex items-center gap-3 p-4 bg-slate-800/50 hover:bg-slate-700/50 rounded-lg border border-slate-700 transition-all"
          >
            <FileText className="w-5 h-5 text-blue-400" />
            <span className="text-white font-medium">Markdown</span>
          </button>
        )}
        {artifacts?.pdf && (
          <button
            onClick={() => downloadFile('report.pdf')}
            className="flex items-center gap-3 p-4 bg-slate-800/50 hover:bg-slate-700/50 rounded-lg border border-slate-700 transition-all"
          >
            <FileText className="w-5 h-5 text-red-400" />
            <span className="text-white font-medium">PDF</span>
          </button>
        )}
        {artifacts?.code && (
          <button
            onClick={() => downloadFile('experiment.py')}
            className="flex items-center gap-3 p-4 bg-slate-800/50 hover:bg-slate-700/50 rounded-lg border border-slate-700 transition-all"
          >
            <FileCode className="w-5 h-5 text-green-400" />
            <span className="text-white font-medium">Code</span>
          </button>
        )}
        {artifacts?.bundle && (
          <button
            onClick={() => downloadFile('bundle.json')}
            className="flex items-center gap-3 p-4 bg-slate-800/50 hover:bg-slate-700/50 rounded-lg border border-slate-700 transition-all"
          >
            <Package className="w-5 h-5 text-purple-400" />
            <span className="text-white font-medium">Bundle</span>
          </button>
        )}
      </div>
    </div>
  )
}




import { FileText, BookOpen, FlaskConical, FileCode } from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'

interface ReportViewerProps {
  results: any
}

export function ReportViewer({ results }: ReportViewerProps) {
  return (
    <div className="space-y-6">
      {/* Ideas Section */}
      {results.ideas && results.ideas.length > 0 && (
        <div className="bg-white/10 dark:bg-slate-800/50 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
          <div className="flex items-center gap-2 mb-4">
            <Sparkles className="w-5 h-5 text-purple-400" />
            <h3 className="text-xl font-bold text-white">Generated Research Ideas</h3>
          </div>
          <div className="space-y-4">
            {results.ideas.map((idea: any, index: number) => (
              <div
                key={index}
                className={`p-4 rounded-lg border ${
                  results.selected_idea?.index === idea.index
                    ? 'bg-blue-500/20 border-blue-500'
                    : 'bg-slate-800/50 border-slate-700'
                }`}
              >
                <h4 className="font-semibold text-white mb-2">
                  {idea.index + 1}. {idea.title}
                </h4>
                <p className="text-sm text-slate-300">{idea.description}</p>
                {results.selected_idea?.index === idea.index && (
                  <span className="inline-block mt-2 px-2 py-1 bg-blue-500 text-white text-xs rounded">
                    Selected
                  </span>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Literature Review */}
      {results.literature_review && (
        <div className="bg-white/10 dark:bg-slate-800/50 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
          <div className="flex items-center gap-2 mb-4">
            <BookOpen className="w-5 h-5 text-green-400" />
            <h3 className="text-xl font-bold text-white">Literature Review</h3>
          </div>
          <p className="text-slate-300 mb-4">
            Reviewed {results.literature_review.paper_count || 0} papers
          </p>
          <div className="text-sm text-slate-400">
            {results.literature_review.summary}
          </div>
        </div>
      )}

      {/* Experiment Results */}
      {results.experiment && (
        <div className="bg-white/10 dark:bg-slate-800/50 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
          <div className="flex items-center gap-2 mb-4">
            <FlaskConical className="w-5 h-5 text-yellow-400" />
            <h3 className="text-xl font-bold text-white">Experimental Results</h3>
          </div>
          {results.experiment.success ? (
            <div className="space-y-4">
              <div className="bg-slate-900 rounded-lg p-4">
                <pre className="text-sm text-green-400 whitespace-pre-wrap">
                  {results.experiment.output}
                </pre>
              </div>
            </div>
          ) : (
            <div className="text-red-400">Experiment failed: {results.experiment.error}</div>
          )}
        </div>
      )}

      {/* Generated Paper */}
      {results.paper && (
        <div className="bg-white/10 dark:bg-slate-800/50 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
          <div className="flex items-center gap-2 mb-4">
            <FileText className="w-5 h-5 text-blue-400" />
            <h3 className="text-xl font-bold text-white">Generated Paper</h3>
          </div>
          <div className="prose prose-invert max-w-none">
            <ReactMarkdown remarkPlugins={[remarkGfm]}>{results.paper}</ReactMarkdown>
          </div>
        </div>
      )}

      {/* Full Report */}
      {results.report && (
        <div className="bg-white/10 dark:bg-slate-800/50 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
          <div className="flex items-center gap-2 mb-4">
            <FileCode className="w-5 h-5 text-purple-400" />
            <h3 className="text-xl font-bold text-white">Full Report</h3>
          </div>
          <div className="prose prose-invert max-w-none">
            <ReactMarkdown remarkPlugins={[remarkGfm]}>{results.report}</ReactMarkdown>
          </div>
        </div>
      )}
    </div>
  )
}

// Add missing import
import { Sparkles } from 'lucide-react'




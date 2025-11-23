import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export interface ResearchRequest {
  domain: string
  idea_index?: number
  max_papers?: number
  min_papers?: number
}

export interface ResearchResponse {
  session_id: string
  status: string
  message: string
}

export interface SessionStatus {
  session_id: string
  status: string
  current_step: string
  progress: number
  results?: any
  error?: string
  created_at: string
  updated_at: string
}

export const api = {
  startResearch: async (request: ResearchRequest): Promise<ResearchResponse> => {
    const response = await axios.post(`${API_URL}/api/v1/research/start`, request)
    return response.data
  },

  getStatus: async (sessionId: string): Promise<SessionStatus> => {
    const response = await axios.get(`${API_URL}/api/v1/research/status/${sessionId}`)
    return response.data
  },

  getResults: async (sessionId: string): Promise<any> => {
    const response = await axios.get(`${API_URL}/api/v1/research/results/${sessionId}`)
    return response.data
  },

  deleteSession: async (sessionId: string): Promise<void> => {
    await axios.delete(`${API_URL}/api/v1/research/${sessionId}`)
  },
}




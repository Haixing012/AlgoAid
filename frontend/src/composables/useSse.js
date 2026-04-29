import { ref } from 'vue'

export function useSse() {
  const isConnecting = ref(false)
  const error = ref(null)

  function connect(url, { onMessage, onComplete, onError }) {
    isConnecting.value = true
    error.value = null

    const token = localStorage.getItem('token')
    const headers = { 'Content-Type': 'application/json' }
    if (token) {
      headers['Authorization'] = `Bearer ${token}`
    }
    fetch(url, { method: 'POST', headers })
      .then(async (response) => {
        const reader = response.body.getReader()
        const decoder = new TextDecoder()
        let buffer = ''

        while (true) {
          const { done, value } = await reader.read()
          if (done) break

          buffer += decoder.decode(value, { stream: true })

          // SSE 消息以 \n\n 分隔，按此切分保证消息完整
          const parts = buffer.split('\n\n')
          // 最后一个可能是不完整的消息片断，留在 buffer 中
          buffer = parts.pop() || ''

          for (const part of parts) {
            const line = part.trim()
            if (!line.startsWith('data: ')) continue

            try {
              const data = JSON.parse(line.slice(6))
              const evt = data.status || data.step
              if (evt === 'completed') {
                isConnecting.value = false
                onComplete?.(data)
              } else if (evt === 'error') {
                error.value = data.error
                isConnecting.value = false
                onError?.(data.error)
              } else {
                onMessage?.(data)
              }
            } catch {
              // skip invalid JSON
            }
          }
        }
        isConnecting.value = false
      })
      .catch((err) => {
        error.value = err.message
        isConnecting.value = false
        onError?.(err.message)
      })
  }

  return { isConnecting, error, connect }
}

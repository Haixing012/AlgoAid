import { ref } from 'vue'

export function useSse() {
  const isConnecting = ref(false)
  const error = ref(null)

  function connect(url, { onMessage, onComplete, onError }) {
    isConnecting.value = true
    error.value = null

    fetch(url, { method: 'POST' })
      .then(async (response) => {
        const reader = response.body.getReader()
        const decoder = new TextDecoder()

        while (true) {
          const { done, value } = await reader.read()
          if (done) break

          const chunk = decoder.decode(value)
          const lines = chunk.split('\n')

          for (const line of lines) {
            if (line.startsWith('data: ')) {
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

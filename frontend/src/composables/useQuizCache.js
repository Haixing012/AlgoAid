const CACHE_PREFIX = 'quiz_cache_'
const CACHE_TTL = 30 * 60 * 1000 // 30 分钟

export function useQuizCache() {
  function key(topicSlug) {
    return CACHE_PREFIX + topicSlug
  }

  function save(topicSlug, data) {
    try {
      const payload = JSON.stringify({ ...data, savedAt: Date.now() })
      localStorage.setItem(key(topicSlug), payload)
    } catch {
      // localStorage full or unavailable — ignore
    }
  }

  function load(topicSlug) {
    try {
      const raw = localStorage.getItem(key(topicSlug))
      if (!raw) return null

      const data = JSON.parse(raw)
      if (!data.savedAt || Date.now() - data.savedAt > CACHE_TTL) {
        remove(topicSlug)
        return null
      }
      return data
    } catch {
      remove(topicSlug)
      return null
    }
  }

  function remove(topicSlug) {
    try {
      localStorage.removeItem(key(topicSlug))
    } catch {
      // ignore
    }
  }

  return { save, load, remove }
}

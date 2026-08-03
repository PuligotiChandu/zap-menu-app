import { useState, useRef, useEffect } from 'react'
import axios from 'axios'

function TypingIndicator() {
  return (
    <div className="typing-indicator" aria-label="Assistant is typing">
      <div className="typing-dot" />
      <div className="typing-dot" />
      <div className="typing-dot" />
    </div>
  )
}

function ChatBubble({ msg }) {
  return (
    <div className={`chat-bubble ${msg.role}`} role="article" aria-label={`${msg.role} message`}>
      {msg.text}
    </div>
  )
}

const WELCOME = {
  role: 'assistant',
  text: '👋 Hi! Ask me anything about the menu — e.g. "suggest something spicy under \u20b9300" or "what is a good vegetarian starter?"',
}

export default function ChatPanel({ onSuggest }) {
  const [messages, setMessages] = useState([WELCOME])
  const [input, setInput] = useState('')
  const [isTyping, setIsTyping] = useState(false)
  const messagesEndRef = useRef(null)

  // Auto-scroll to bottom on new message
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, isTyping])

  const clearChat = () => {
    setMessages([WELCOME])
    onSuggest([])
  }

  const sendMessage = async () => {
    const text = input.trim()
    if (!text || isTyping) return

    setInput('')
    setMessages(prev => [...prev, { role: 'user', text }])
    setIsTyping(true)
    // Clear highlights while waiting
    onSuggest([])

    try {
      const res = await axios.post('/api/chat/', { message: text })
      const { answer, suggested_item_ids } = res.data

      setMessages(prev => [...prev, { role: 'assistant', text: answer }])
      onSuggest(suggested_item_ids || [])
    } catch {
      setMessages(prev => [
        ...prev,
        { role: 'error', text: '⚠️ Failed to reach the assistant. Please try again.' },
      ])
      onSuggest([])
    } finally {
      setIsTyping(false)
    }
  }

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  return (
    <div className="chat-panel" role="region" aria-label="AI Menu Assistant">
      {/* Header */}
      <div
        className="d-flex align-items-center justify-content-between px-3 py-2"
        style={{
          background: '#1a1a2e',
          color: '#fff',
          borderRadius: '12px 12px 0 0',
        }}
      >
        <span style={{ fontWeight: 600, fontSize: '0.95rem' }}>🤖 Menu Assistant</span>
        <button
          className="btn btn-sm btn-outline-light"
          style={{ fontSize: '0.75rem', borderRadius: '12px' }}
          onClick={clearChat}
          title="Clear chat and highlights"
        >
          Clear
        </button>
      </div>

      {/* Messages */}
      <div className="chat-messages" aria-live="polite" aria-relevant="additions">
        {messages.map((msg, i) => (
          <ChatBubble key={i} msg={msg} />
        ))}
        {isTyping && <TypingIndicator />}
        <div ref={messagesEndRef} />
      </div>

      {/* Input */}
      <div className="chat-input-area">
        <input
          type="text"
          className="form-control"
          placeholder="Ask about the menu…"
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          disabled={isTyping}
          aria-label="Chat message input"
          maxLength={300}
        />
        <button
          className="btn-send"
          onClick={sendMessage}
          disabled={isTyping || !input.trim()}
          aria-label="Send message"
        >
          Send
        </button>
      </div>
    </div>
  )
}

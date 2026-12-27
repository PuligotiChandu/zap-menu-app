import { useState, useEffect, useCallback } from 'react'
import axios from 'axios'
import CartBar from './components/CartBar'
import CartOffcanvas from './components/CartOffcanvas'
import MenuGrid from './components/MenuGrid'
import ChatPanel from './components/ChatPanel'

const CART_KEY = 'zap_menu_cart'

function loadCartFromStorage() {
  try {
    const raw = localStorage.getItem(CART_KEY)
    return raw ? JSON.parse(raw) : []
  } catch {
    return []
  }
}

export default function App() {
  const [menuItems, setMenuItems] = useState([])
  const [menuLoading, setMenuLoading] = useState(true)
  const [menuError, setMenuError] = useState(null)

  const [cart, setCart] = useState(loadCartFromStorage)
  const [showCart, setShowCart] = useState(false)

  const [suggestedIds, setSuggestedIds] = useState([])
  const [activeCategory, setActiveCategory] = useState('all')

  // Persist cart to localStorage on every change
  useEffect(() => {
    localStorage.setItem(CART_KEY, JSON.stringify(cart))
  }, [cart])

  // Fetch menu on mount
  useEffect(() => {
    axios.get('/api/menu/')
      .then(res => {
        setMenuItems(res.data.results)
        setMenuLoading(false)
      })
      .catch(err => {
        setMenuError('Failed to load menu. Make sure the backend is running.')
        setMenuLoading(false)
      })
  }, [])

  // Cart helpers
  const addToCart = useCallback((item) => {
    setCart(prev => {
      const existing = prev.find(c => c.id === item.id)
      if (existing) {
        return prev.map(c => c.id === item.id ? { ...c, qty: c.qty + 1 } : c)
      }
      return [...prev, { ...item, qty: 1 }]
    })
  }, [])

  const removeFromCart = useCallback((id) => {
    setCart(prev => prev.filter(c => c.id !== id))
  }, [])

  const updateQty = useCallback((id, qty) => {
    if (qty < 1) {
      setCart(prev => prev.filter(c => c.id !== id))
    } else {
      setCart(prev => prev.map(c => c.id === id ? { ...c, qty } : c))
    }
  }, [])

  // Derived cart values — computed on every render, no separate state
  const cartCount = cart.reduce((sum, c) => sum + c.qty, 0)
  const cartTotal = cart.reduce((sum, c) => sum + parseFloat(c.price) * c.qty, 0)

  // Filtered menu
  const filteredItems = activeCategory === 'all'
    ? menuItems
    : menuItems.filter(i => i.category === activeCategory)

  return (
    <>
      {/* Section 1: Sticky Cart Bar */}
      <CartBar
        cartCount={cartCount}
        cartTotal={cartTotal}
        onViewCart={() => setShowCart(true)}
      />

      {/* Cart Offcanvas */}
      <CartOffcanvas
        show={showCart}
        cart={cart}
        cartTotal={cartTotal}
        onClose={() => setShowCart(false)}
        onRemove={removeFromCart}
        onUpdateQty={updateQty}
      />

      <div className="container-fluid px-3 py-3" style={{ maxWidth: '1400px', margin: '0 auto' }}>
        <div className="row g-3">
          {/* Section 2: Menu Grid — 8 cols desktop */}
          <div className="col-12 col-lg-8">
            <MenuGrid
              items={filteredItems}
              loading={menuLoading}
              error={menuError}
              suggestedIds={suggestedIds}
              activeCategory={activeCategory}
              onCategoryChange={setActiveCategory}
              cart={cart}
              onAddToCart={addToCart}
              onUpdateQty={updateQty}
            />
          </div>

          {/* Section 3: Chat Panel — 4 cols desktop */}
          <div className="col-12 col-lg-4">
            <ChatPanel onSuggest={setSuggestedIds} />
          </div>
        </div>
      </div>
    </>
  )
}

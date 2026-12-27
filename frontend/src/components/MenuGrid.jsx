import MenuCard from './MenuCard'

const CATEGORIES = [
  { key: 'all', label: '🍽️ All' },
  { key: 'starter', label: '🥗 Starter' },
  { key: 'main', label: '🍛 Main' },
  { key: 'dessert', label: '🍮 Dessert' },
  { key: 'drink', label: '🥤 Drink' },
]

export default function MenuGrid({
  items, loading, error, suggestedIds,
  activeCategory, onCategoryChange, cart, onAddToCart, onUpdateQty
}) {
  if (loading) {
    return (
      <div className="text-center py-5">
        <div className="spinner-border" style={{ color: 'var(--primary)' }} role="status">
          <span className="visually-hidden">Loading menu…</span>
        </div>
        <p className="mt-3 text-muted">Loading menu…</p>
      </div>
    )
  }

  if (error) {
    return (
      <div className="alert alert-danger" role="alert">
        {error}
      </div>
    )
  }

  return (
    <div>
      {/* Category filter — Stretch Goal */}
      <div className="category-filter">
        {CATEGORIES.map(cat => (
          <button
            key={cat.key}
            className={activeCategory === cat.key ? 'active' : ''}
            onClick={() => onCategoryChange(cat.key)}
            aria-pressed={activeCategory === cat.key}
          >
            {cat.label}
          </button>
        ))}
      </div>

      {items.length === 0 ? (
        <div className="text-center py-5 text-muted">
          <p style={{ fontSize: '2rem' }}>🔍</p>
          <p>No items in this category.</p>
        </div>
      ) : (
        <div className="row row-cols-1 row-cols-sm-2 row-cols-md-3 g-3">
          {items.map(item => (
            <div key={item.id} className="col">
              <MenuCard
                item={item}
                isSuggested={suggestedIds.includes(item.id)}
                quantity={cart.find(cartItem => cartItem.id === item.id)?.qty || 0}
                onAddToCart={onAddToCart}
                onUpdateQty={onUpdateQty}
              />
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

const PLACEHOLDER = 'https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=400'

export default function MenuCard({ item, isSuggested, quantity, onAddToCart, onUpdateQty }) {
  return (
    <div className={`menu-card card${isSuggested ? ' suggested' : ''}`}>
      <img
        src={item.image_url || PLACEHOLDER}
        alt={item.name}
        onError={e => { e.target.src = PLACEHOLDER }}
        loading="lazy"
      />
      <div className="card-body d-flex flex-column">
        {/* Badges row */}
        <div className="d-flex flex-wrap gap-1 mb-1">
          {item.is_veg
            ? <span className="badge-veg">🟢 Veg</span>
            : <span className="badge-nonveg">🔴 Non-Veg</span>
          }
          {item.is_spicy && <span className="badge-spicy">🌶️ Spicy</span>}
          {isSuggested && <span className="badge-suggested">⭐ Suggested by AI</span>}
        </div>

        <h6 className="card-title">{item.name}</h6>
        <p className="card-text">{item.description}</p>

        <div className="d-flex align-items-center justify-content-between mt-auto">
          <span className="price">₹{parseFloat(item.price).toFixed(0)}</span>
          {quantity > 0 ? (
            <div className="quantity-control" role="group" aria-label={`${item.name} quantity`}>
              <button
                type="button"
                onClick={() => onUpdateQty(item.id, quantity - 1)}
                aria-label={`Decrease ${item.name} quantity`}
              >
                −
              </button>
              <span aria-live="polite">{quantity}</span>
              <button
                type="button"
                onClick={() => onUpdateQty(item.id, quantity + 1)}
                aria-label={`Increase ${item.name} quantity`}
              >
                +
              </button>
            </div>
          ) : (
            <button
              className="btn btn-sm"
              style={{
                background: 'var(--primary)',
                color: '#fff',
                borderRadius: '20px',
                fontSize: '0.78rem',
                padding: '0.3rem 0.8rem',
                border: 'none',
                transition: 'opacity 0.2s',
              }}
              onClick={() => onAddToCart(item)}
              aria-label={`Add ${item.name} to cart`}
            >
              + Add
            </button>
          )}
        </div>
      </div>
    </div>
  )
}

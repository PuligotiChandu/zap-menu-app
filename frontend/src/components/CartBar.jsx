export default function CartBar({ cartCount, cartTotal, onViewCart }) {
  return (
    <div className="cart-bar">
      <span className="brand">🍽️ ZapMenu</span>
      <div className="cart-info">
        <span>
          🛒 Cart: <strong>{cartCount}</strong> item{cartCount !== 1 ? 's' : ''}
          {cartCount > 0 && (
            <> &middot; Total <strong>₹{cartTotal.toFixed(0)}</strong></>
          )}
        </span>
        {cartCount > 0 && (
          <button
            className="btn btn-sm btn-outline-light"
            style={{ borderRadius: '20px', fontSize: '0.8rem' }}
            onClick={onViewCart}
          >
            View
          </button>
        )}
      </div>
    </div>
  )
}

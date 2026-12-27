import { useEffect, useRef } from 'react'
import { Offcanvas } from 'bootstrap'

export default function CartOffcanvas({ show, cart, cartTotal, onClose, onRemove, onUpdateQty }) {
  const offcanvasRef = useRef(null)
  const bsRef = useRef(null)

  useEffect(() => {
    // Bootstrap offcanvas init
    if (offcanvasRef.current) {
      bsRef.current = new Offcanvas(offcanvasRef.current, { backdrop: true })
      offcanvasRef.current.addEventListener('hidden.bs.offcanvas', onClose)
    }
    return () => {
      if (offcanvasRef.current) {
        offcanvasRef.current.removeEventListener('hidden.bs.offcanvas', onClose)
      }
      bsRef.current?.dispose()
    }
  }, [])

  useEffect(() => {
    if (!bsRef.current) return
    if (show) bsRef.current.show()
    else bsRef.current.hide()
  }, [show])

  return (
    <div
      className="offcanvas offcanvas-end"
      tabIndex="-1"
      id="cartOffcanvas"
      aria-labelledby="cartOffcanvasLabel"
      ref={offcanvasRef}
      style={{ width: '360px' }}
    >
      <div className="offcanvas-header" style={{ background: '#1a1a2e', color: '#fff' }}>
        <h5 className="offcanvas-title" id="cartOffcanvasLabel">🛒 Your Cart</h5>
        <button
          type="button"
          className="btn-close btn-close-white"
          aria-label="Close"
          onClick={onClose}
        />
      </div>
      <div className="offcanvas-body">
        {cart.length === 0 ? (
          <div className="text-center text-muted mt-4">
            <p style={{ fontSize: '2rem' }}>🍽️</p>
            <p>Your cart is empty.</p>
            <p className="small">Add items from the menu!</p>
          </div>
        ) : (
          <>
            {cart.map(item => (
              <div key={item.id} className="cart-item-row">
                <div style={{ flex: 1 }}>
                  <div style={{ fontWeight: 600 }}>{item.name}</div>
                  <div style={{ color: '#888', fontSize: '0.8rem' }}>₹{parseFloat(item.price).toFixed(0)} each</div>
                </div>
                <div className="d-flex align-items-center gap-2">
                  <div className="input-group input-group-sm" style={{ width: '90px' }}>
                    <button
                      type="button"
                      className="btn btn-outline-secondary btn-sm"
                      onClick={() => onUpdateQty(item.id, item.qty - 1)}
                      aria-label={`Decrease ${item.name} quantity`}
                    >−</button>
                    <span className="input-group-text" style={{ minWidth: '32px', justifyContent: 'center' }}>
                      {item.qty}
                    </span>
                    <button
                      type="button"
                      className="btn btn-outline-secondary btn-sm"
                      onClick={() => onUpdateQty(item.id, item.qty + 1)}
                      aria-label={`Increase ${item.name} quantity`}
                    >+</button>
                  </div>
                  <span style={{ fontWeight: 600, minWidth: '48px', textAlign: 'right' }}>
                    ₹{(parseFloat(item.price) * item.qty).toFixed(0)}
                  </span>
                  <button
                    type="button"
                    className="btn btn-sm btn-outline-danger"
                    style={{ borderRadius: '50%', width: '28px', height: '28px', padding: 0, lineHeight: 1 }}
                    onClick={() => onRemove(item.id)}
                    aria-label={`Remove ${item.name}`}
                  >×</button>
                </div>
              </div>
            ))}
            <div className="cart-total text-end mt-3">
              Total: ₹{cartTotal.toFixed(0)}
            </div>
          </>
        )}
      </div>
    </div>
  )
}

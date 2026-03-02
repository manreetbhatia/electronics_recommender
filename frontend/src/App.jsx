import React, { useEffect, useState } from "react";

const API_BASE = "http://127.0.0.1:8000/api";

export default function App() {
  const [products, setProducts] = useState([]);
  const [selectedProduct, setSelectedProduct] = useState("");
  const [topK, setTopK] = useState(10);
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    // Load a sample of product names for the dropdown
    fetch(`${API_BASE}/products?limit=100`)
      .then((res) => res.json())
      .then((data) => {
        setProducts(data.products || []);
      })
      .catch((err) => {
        console.error("Failed to fetch products", err);
      });
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setRecommendations([]);

    if (!selectedProduct.trim()) {
      setError("Please select or enter a product name.");
      return;
    }

    setLoading(true);
    try {
      const res = await fetch(`${API_BASE}/recommend`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          product_name: selectedProduct,
          top_k: Number(topK) || 10,
        }),
      });

      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.error || data.detail || "Request failed");
      }
      setRecommendations(data.recommendations || []);
    } catch (err) {
      console.error(err);
      setError(err.message || "Something went wrong.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>Electronics Recommender</h1>
        <p>Select a product and see similar recommendations.</p>
      </header>

      <main className="main">
        <form className="card" onSubmit={handleSubmit}>
          <label className="label">
            Product
            <input
              list="products-list"
              className="input"
              placeholder="Start typing or choose from list"
              value={selectedProduct}
              onChange={(e) => setSelectedProduct(e.target.value)}
            />
            <datalist id="products-list">
              {products.map((name) => (
                <option key={name} value={name} />
              ))}
            </datalist>
          </label>

          <label className="label">
            Number of recommendations
            <input
              type="number"
              min="1"
              max="20"
              className="input"
              value={topK}
              onChange={(e) => setTopK(e.target.value)}
            />
          </label>

          <button type="submit" className="button" disabled={loading}>
            {loading ? "Loading..." : "Get Recommendations"}
          </button>

          {error && <div className="error">{error}</div>}
        </form>

        <section className="results">
          {recommendations.map((item) => (
            <article key={item.name + item.link} className="result-card">
              <img
                src={item.image}
                alt={item.name}
                className="result-image"
                loading="lazy"
              />
              <div className="result-body">
                <h2 className="result-title">{item.name}</h2>
                <p className="result-meta">
                  Rating: {item.ratings} ({item.no_of_ratings} reviews)
                </p>
                <p className="result-price">
                  <span className="discount">{item.discount_price}</span>{" "}
                  <span className="actual">{item.actual_price}</span>
                </p>
                <a
                  href={item.link}
                  target="_blank"
                  rel="noreferrer"
                  className="result-link"
                >
                  View on Amazon
                </a>
              </div>
            </article>
          ))}

          {!loading && !error && recommendations.length === 0 && (
            <p className="hint">
              Choose a product and click &quot;Get Recommendations&quot; to see
              similar items.
            </p>
          )}
        </section>
      </main>
    </div>
  );
}


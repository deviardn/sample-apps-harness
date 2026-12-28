import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";

const rupiah = new Intl.NumberFormat("id-ID", { style: "currency", currency: "IDR", maximumFractionDigits: 0 });

function App() {
  const [items, setItems] = useState([]);
  const [error, setError] = useState("");

  async function load() {
    const res = await fetch("/api/expenses");
    if (!res.ok) throw new Error();
    setItems(await res.json());
  }

  const attempt = (action) => action().then(() => setError("")).catch(() => setError("Gagal menghubungi API. Coba lagi."));

  useEffect(() => { attempt(load); }, []);

  function submit(event) {
    event.preventDefault();
    const form = event.target;
    const data = Object.fromEntries(new FormData(form));
    attempt(async () => {
      const res = await fetch("/api/expenses", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...data, amount: Number(data.amount) }),
      });
      if (!res.ok) throw new Error();
      form.reset();
      await load();
    });
  }

  const remove = (id) => attempt(async () => {
    const res = await fetch(`/api/expenses/${id}`, { method: "DELETE" });
    if (!res.ok) throw new Error();
    await load();
  });

  const total = items.reduce((sum, item) => sum + item.amount, 0);

  return (
    <main style={{ maxWidth: 560, margin: "2rem auto", fontFamily: "system-ui" }}>
      <h1>Pengeluaran</h1>
      <form onSubmit={submit} style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
        <input name="spent_on" type="date" aria-label="Tanggal" required />
        <input name="note" placeholder="Keterangan" aria-label="Keterangan" maxLength={200} required />
        <input name="amount" type="number" min="1" placeholder="Jumlah" aria-label="Jumlah" required />
        <button>Simpan</button>
      </form>
      {error && <p role="alert">{error}</p>}
      {items.length === 0 ? <p>Belum ada pengeluaran.</p> : (
        <ul>
          {items.map((item) => (
            <li key={item.id}>
              {item.spent_on}: {item.note}, {rupiah.format(item.amount)}{" "}
              <button onClick={() => remove(item.id)}>Hapus</button>
            </li>
          ))}
        </ul>
      )}
      <p>
        <strong>Total pengeluaran: {rupiah.format(total)}</strong> ({items.length} transaksi)
      </p>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);

# cockpit-demo

Pencatat pengeluaran. Aplikasi latihan untuk herdr-cockpit, tanpa data asli.

## Susunan
- `backend/app.py`: API FastAPI, data di SQLite (`EXPENSES_DB`, default `backend/expenses.db`).
- `backend/tests/`: test pytest.
- `frontend/`: satu halaman React (Vite), memanggil `/api` lewat proxy ke port 8010.

## Perintah
- Test: `python -m pytest backend`
- API: `python -m uvicorn app:app --app-dir backend --port 8010`
- UI: `cd frontend && npm install && npm run dev`
- Build UI: `npm run build` (di folder `frontend`)

## Aturan
- Jumlah uang disimpan sebagai bilangan bulat rupiah.
- Setiap perubahan perilaku API disertai test.
- Teks antarmuka dalam bahasa Indonesia.

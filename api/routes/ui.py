from fastapi import APIRouter
from fastapi.responses import HTMLResponse

ui_router = APIRouter(
    tags=["ui"],
)

@ui_router.get("/", response_class=HTMLResponse)
def index():
    return """
<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Dự đoán giá nhà</title>
  <style>
    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: #f4f7fb;
      color: #1f2937;
      font-family: Arial, sans-serif;
      padding: 24px;
    }

    main {
      width: 100%;
      max-width: 460px;
      background: #ffffff;
      border-radius: 16px;
      box-shadow: 0 18px 45px rgba(15, 23, 42, 0.12);
      padding: 28px;
    }

    h1 {
      margin: 0 0 8px;
      font-size: 28px;
    }

    p {
      margin: 0 0 24px;
      color: #64748b;
    }

    label {
      display: block;
      margin-top: 16px;
      font-weight: 600;
    }

    input {
      width: 100%;
      margin-top: 8px;
      padding: 12px 14px;
      border: 1px solid #cbd5e1;
      border-radius: 10px;
      font-size: 16px;
    }

    button {
      width: 100%;
      margin-top: 24px;
      padding: 13px 16px;
      border: 0;
      border-radius: 10px;
      background: #2563eb;
      color: #ffffff;
      font-size: 16px;
      font-weight: 700;
      cursor: pointer;
    }

    button:disabled {
      opacity: 0.7;
      cursor: not-allowed;
    }

    #result {
      margin-top: 20px;
      min-height: 28px;
      font-weight: 700;
    }

    .error {
      color: #dc2626;
    }
  </style>
</head>
<body>
  <main>
    <h1>Dự đoán giá nhà</h1>
    <p>Nhập thông tin căn nhà để nhận giá dự đoán từ mô hình.</p>

    <form id="predict-form">
      <label for="area">Diện tích (m²)</label>
      <input id="area" name="area_m2" type="number" min="1" step="0.01" required />

      <label for="bedrooms">Số phòng ngủ</label>
      <input id="bedrooms" name="bedrooms" type="number" min="0" step="1" required />

      <label for="age">Tuổi nhà (năm)</label>
      <input id="age" name="house_age_years" type="number" min="0" step="0.1" required />

      <button type="submit">Dự đoán</button>
    </form>

    <div id="result"></div>
  </main>

  <script>
    const form = document.getElementById("predict-form");
    const result = document.getElementById("result");
    const button = form.querySelector("button");

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      result.className = "";
      result.textContent = "Đang dự đoán...";
      button.disabled = true;

      const formData = new FormData(form);
      const payload = {
        area_m2: Number(formData.get("area_m2")),
        bedrooms: Number(formData.get("bedrooms")),
        house_age_years: Number(formData.get("house_age_years")),
      };

      try {
        const response = await fetch("/house/predict", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(payload),
        });

        if (!response.ok) {
          throw new Error("Không thể gọi API dự đoán.");
        }

        const data = await response.json();
        const prediction = Number(data.prediction).toLocaleString("vi-VN", {
          maximumFractionDigits: 2,
        });
        result.textContent = `Giá dự đoán: ${prediction}`;
      } catch (error) {
        result.className = "error";
        result.textContent = error.message;
      } finally {
        button.disabled = false;
      }
    });
  </script>
</body>
</html>
"""
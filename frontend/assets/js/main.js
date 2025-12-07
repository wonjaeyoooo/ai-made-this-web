// frontend/assets/js/main.js
const API_URL = "http://localhost:8000";

document.getElementById("aiForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const prompt = document.getElementById("prompt").value.trim();
  if (!prompt) return alert("프롬프트를 입력하세요!");

  const resultDiv = document.getElementById("result");
  const generatedCode = document.getElementById("generatedCode");
  const btn = e.target.querySelector("button");

  btn.disabled = true;
  btn.innerHTML = 'AI 생성 중...';

  try {
    // POST는 유지 + prompt는 query string으로 넘김!
    const response = await fetch(
      API_URL + '/ai/generate?prompt='+encodeURIComponent(prompt),
      {
        method: "POST",           // POST 그대로
        headers: {
          "Content-Type": "application/json"   // body는 없어도 헤더는 남겨둬도 OK
        }
        // body는 안 보냄!
      }
    );

    if (!response.ok) throw new Error(`HTTP ${response.status}`);

    const data = await response.json();

    generatedCode.textContent = data.result || JSON.stringify(data, null, 2);
    resultDiv.style.display = "block";

    // 해커톤 최고의 디버깅 팁: URL 콘솔에 출력
    console.log("지금 호출한 URL (복사해서 바로 테스트 가능):");
    console.log(`${API_URL}/ai/generate?prompt=${encodeURIComponent(prompt)}`);

  } catch (err) {
    alert("에러 발생: " + err.message);
  } finally {
    btn.disabled = false;
    btn.innerHTML = 'AI로 생성하기';
  }
});
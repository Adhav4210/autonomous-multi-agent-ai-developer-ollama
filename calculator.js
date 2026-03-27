
function calculate() {
  const num1 = document.getElementById("num1").value;
  const operator = document.getElementById("operator").value;
  const num2 = document.getElementById("num2").value;

  fetch('/calculate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ num1, operator, num2 }),
  })
  .then(response => response.json())
  .then(data => {
    const result = document.getElementById("result");
    result.value = data.result;
  });
}

document.addEventListener('DOMContentLoaded', () => {
  const calculateButton = document.getElementById("calculate-button");
  calculateButton.addEventListener('click', calculate);
});
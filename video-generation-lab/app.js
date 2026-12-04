// 동일 조건 비교를 위한 실험표와 예상 비용을 계산합니다.
const field = id => document.getElementById(id);
document.querySelector('form').addEventListener('submit', event => {
  event.preventDefault();
  const attempts = field('attempts').valueAsNumber;
  const cost = attempts * field('price').valueAsNumber;
  field('result').textContent = [
    field('model').value + ' · ' + field('duration').value + '초 · ' + attempts + '회',
    '예상 생성 비용 $' + cost.toFixed(2) + ' (입력한 단가 기준)',
    field('shot').value.trim(),
    '비교 기록: 참조 파일 / 설정 / 결과 링크 / 채택 여부',
    '컷 검토: 얼굴 / 제품 형태 / 동작 / 카메라 / 오디오'
  ].join('\n');
});

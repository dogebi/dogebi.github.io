/* content.js — 사이트 텍스트 데이터 (4개 언어)
 * app.js 가 window.CONTENT[window.LANG] 를 읽어 차트·타임라인·프레임을 렌더한다.
 * 여기만 고치면 4개 페이지가 동시에 바뀐다. 숫자형 데이터는 window.BARS 에 둔다.
 */

window.VIDEO_ID = '__VIDEO_ID__';
window.BYTES_PER_TOKEN = 2.2;          // 토큰당 읽는 GB (영상 근거)
window.CALC = { vram: 672, ram: 102.4, perToken: 2.2 };

/* 대역폭 차트 (GB/s). id 는 models 사전의 키. */
window.BARS = [
  { id: 'a', sub: '256GB', v: 89.6,  group: 'pc' },
  { id: 'b', sub: '256GB', v: 102.4, group: 'pc' },
  { id: 'c', sub: '32GB',  v: 136.5, group: 'pc' },
  { id: 'd', sub: '—',     v: 152,   group: 'pc' },
  { id: 'e', sub: '128GB', v: 273,   group: 'unified' },
  { id: 'f', sub: '128GB', v: 300,   group: 'unified' },
  { id: 'g', sub: '64GB',  v: 307,   group: 'unified' },
  { id: 'h', sub: '—',     v: 614,   group: 'unified' },
  { id: 'i', sub: '8GB',   v: 384,   group: 'gpu' },
  { id: 'j', sub: '12GB',  v: 672,   group: 'gpu' },
  { id: 'k', sub: '32GB',  v: 1792,  group: 'gpu' },
  { id: 'l', sub: '80GB',  v: 3300,  group: 'server' }
];

window.CONTENT = {
  ko: {
    models: { a: 'DDR5-5600 · 2ch', b: 'DDR5-6400 · 2ch', c: 'LPDDR5X-8533', d: 'Snapdragon X2 Elite',
              e: 'DGX Spark', f: 'RTX Spark 데스크톱', g: 'M5 Pro 맥북 프로', h: 'M5 Max',
              i: '노트북 RTX 5060', j: 'RTX 5070', k: 'RTX 5090', l: 'H100 HBM (서버)' },
    chapters: [ ['00:00', '구간 제목'], ['00:30', '구간 제목'] ],
    frames: [ { src: 'f01.jpg', t: '00:08', title: '프레임 제목', body: '프레임 설명.' } ]
  },
  en: {
    models: { a: 'DDR5-5600 · 2ch', b: 'DDR5-6400 · 2ch', c: 'LPDDR5X-8533', d: 'Snapdragon X2 Elite',
              e: 'DGX Spark', f: 'RTX Spark desktop', g: 'M5 Pro MacBook Pro', h: 'M5 Max',
              i: 'RTX 5060 laptop', j: 'RTX 5070', k: 'RTX 5090', l: 'H100 HBM (server)' },
    chapters: [ ['00:00', 'Section title'], ['00:30', 'Section title'] ],
    frames: [ { src: 'f01.jpg', t: '00:08', title: 'Frame title', body: 'Frame description.' } ]
  },
  zh: {
    models: { a: 'DDR5-5600 · 双通道', b: 'DDR5-6400 · 双通道', c: 'LPDDR5X-8533', d: '骁龙 X2 Elite',
              e: 'DGX Spark', f: 'RTX Spark 台式机', g: 'M5 Pro MacBook Pro', h: 'M5 Max',
              i: 'RTX 5060 笔记本', j: 'RTX 5070', k: 'RTX 5090', l: 'H100 HBM（服务器）' },
    chapters: [ ['00:00', '段落标题'], ['00:30', '段落标题'] ],
    frames: [ { src: 'f01.jpg', t: '00:08', title: '画面标题', body: '画面说明。' } ]
  },
  ja: {
    models: { a: 'DDR5-5600 · 2ch', b: 'DDR5-6400 · 2ch', c: 'LPDDR5X-8533', d: 'Snapdragon X2 Elite',
              e: 'DGX Spark', f: 'RTX Spark デスクトップ', g: 'M5 Pro MacBook Pro', h: 'M5 Max',
              i: 'RTX 5060 ノート', j: 'RTX 5070', k: 'RTX 5090', l: 'H100 HBM（サーバー）' },
    chapters: [ ['00:00', '区間タイトル'], ['00:30', '区間タイトル'] ],
    frames: [ { src: 'f01.jpg', t: '00:08', title: 'フレーム見出し', body: 'フレーム説明。' } ]
  }
};

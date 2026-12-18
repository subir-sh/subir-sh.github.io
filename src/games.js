export const games = [
  {
    id: 'chronos',
    title: 'Chronos',
    genre: '턴제 3D 퍼즐',
    color: '#b8c5da',
    description: '과거의 나와 함께 출구까지 길을 만드는 턴제 퍼즐.\n현재의 나와 분신이 버튼, 상자, 발판을 나눠 맡습니다.',
    play: 'https://subir-sh.itch.io/chronos-remake',
    environment: 'PC / 키보드',
    images: [
      { src: 'chronos-turns.webp', size: [1600, 900], alt: '분신이 계단 밑에서 큰 상자를 밀고, 위쪽에 턴별 행동 기록이 보이는 화면' },
      { src: 'chronos-lasers.webp', size: [1600, 900], alt: '분신이 발판을 지키는 동안 플레이어가 레이저 사이를 지나가는 화면' },
    ],
    walkthrough: [
      { src: 'chronos-guide-move.webp', alt: '플레이어가 출발점에서 두 칸 앞으로 움직인 직후', title: '먼저 움직이기', keys: ['W', 'A', 'S', 'D'], text: '이동 키를 한 번 누를 때마다 한 턴 움직입니다.' },
      { src: 'chronos-guide-rewind.webp', alt: '시간 되돌리기를 켜고 과거로 돌아가는 중인 플레이어와 위쪽의 행동 기록', title: '이전 턴으로 돌아가기', keys: ['Space', 'Q'], text: 'Space로 시간 되돌리기를 켠 뒤, Q를 눌러 한 턴씩 과거로 돌아갑니다.' },
      { src: 'chronos-guide-clone.webp', alt: '위쪽은 새 길로 움직인 플레이어, 아래쪽은 이전 행동을 따라 발판으로 가는 분신', title: '분신과 같이 움직이기', keys: ['Space'], text: 'Space를 다시 누르고 다른 방향으로 움직입니다.\n흰 토끼가 현재의 나, 주황색 토끼가 이전 경로를 따라가는 분신입니다.' },
    ],
    credit: '팀 제작 / 턴 진행, 시간 되돌리기와 분신 재생 담당',
  },
  {
    id: 'yeonieum',
    title: 'WordLink',
    detailTitle: 'WordLink / 연이음',
    genre: '단어 카드 퍼즐',
    color: '#b0cce4',
    description: '주어진 단어 두 개를 손패의 카드로 연결하는 일일 퍼즐.',
    play: 'https://miniron-v.github.io/yeonieum/',
    playLabel: '오늘의 퍼즐 풀기',
    images: [
      { src: 'yeonieum-daily.webp', size: [1200, 675], alt: '연이음 일일 퍼즐에서 시작과 끝 단어, 손패, 제출 버튼이 보이는 화면' },
    ],
    credit: '팀 제작 / 단어 관계와 연결 판정 담당',
  },
  {
    id: 'synthex',
    title: 'Synthex',
    genre: '로그라이크 덱빌딩',
    color: '#c9d7a3',
    description: '불, 물, 흙의 위력을 바꾸고 조합하는 로그라이크 카드 게임.\n손패의 원소와 장착한 마법을 엮어 적을 물리치고, 다음 전투를 위한 덱과 마법서를 만들어 갑니다.',
    play: 'https://subir-sh.itch.io/synthex',
    environment: 'PC / 마우스',
    images: [
      { src: 'synthex-title.webp', size: [1280, 720], alt: 'Synthex: 불, 물, 흙을 쓰는 세 인물이 나란히 있는 데모 시작 화면' },
      { src: 'synthex-battle.webp', size: [1280, 720], alt: 'Synthex: 껍질짐승을 상대하며 불 원소 두 개로 화염창을 준비한 전투 화면' },
      { src: 'synthex-map.webp', size: [1280, 720], alt: 'Synthex: 협곡을 따라 전투와 상점으로 이어지는 첫 번째 막의 지도' },
      { src: 'synthex-spellbook.webp', size: [1280, 720], alt: 'Synthex: 펼친 마법서에서 원소 조합과 마법 효과를 살펴보는 화면' },
    ],
    steps: ['손패에서 재료로 쓸 원소와 사용할 마법을 클릭합니다.', '대상이 필요한 마법은 드래그해 조준합니다.\n남은 원소로 계속 시전할 수 있습니다.', '행동을 마치면 화면의 턴 종료 버튼을 누릅니다.\n전투 사이에 덱과 장착 마법을 정비하세요.'],
    controls: [],
    tip: '마법을 뽑는 대신, 마법의 재료가 되는 원소를 뽑습니다.',
  },
  {
    id: 'ligature',
    title: 'Ligature',
    genre: '리듬게임',
    color: '#8bded5',
    description: '고정된 레인 없이, 마우스로 하나의 캐처를 움직이는 리듬게임.\n노트의 가로 범위를 받고, 리본처럼 이어지는 롱노트의 경로를 따라 연주합니다.',
    play: 'https://subir-sh.itch.io/ligature',
    environment: 'PC / 키보드와 마우스',
    images: [
      { src: 'ligature-performance.webp', size: [1280, 720], alt: 'Ligature: 주황 롱노트의 곡선을 따라가며 흰 타건 노트를 받는 장면' },
      { src: 'ligature-sweep.webp', size: [1440, 810], alt: 'Ligature: 민트색 받기 노트를 따라 이동하며 GREAT 판정이 표시된 화면' },
      { src: 'ligature-selection.webp', size: [960, 600], alt: 'Ligature: Chronomia와 Wizdomiot를 고르고 채보를 선택하는 데모 화면' },
    ],
    steps: [],
    controls: [],
    tip: '브라우저에서는 상대 이동과 커서 잠금이 기본입니다.\n절대 위치 방식은 게임 설정에서 선택할 수 있습니다.',
    guide: {
      start: '게임 화면 클릭 → 곡 선택 → 난이도 선택 →',
      basic: { src: 'assets/manuals/ligature-basic.svg', alt: '노트와 캐처의 가로 범위를 겹치고 판정선에서 입력하는 도해', text: ['마우스로 캐처를 움직여 노트의 가로 범위와 겹칩니다.\n노트 중앙을 정확히 맞출 필요는 없습니다.', '노트가 판정선에 닿는 순간, 종류에 맞는 입력을 누릅니다.'] },
      notes: [
        { kind: 'key', label: '흰 노트', keys: ['Z', 'X'] },
        { kind: 'chord', label: '노란 노트', keys: ['Z', 'X'] },
        { kind: 'click', label: '주황 노트', keys: ['좌클릭', '우클릭'] },
        { kind: 'catch', label: '민트 노트', action: '입력 없이 받기' },
      ],
      noteTip: '흰 노트는 Z와 X를 번갈아 써도 됩니다.\n노란 노트는 두 키를 모두 새로 눌러야 합니다.',
      lessons: [
        { title: '롱노트', src: 'assets/manuals/ligature-hold.svg', alt: '캐처가 주황 롱노트의 몸통과 겹친 상태를 유지하는 도해', text: ['입력을 유지하며 캐처와 롱노트 몸통의 가로 범위를 겹칩니다.\n마름모는 틱 시점을 표시합니다.'] },
        { title: '스윕', src: 'assets/manuals/ligature-sweep.svg', alt: '분리된 민트 노트의 순서에 맞춰 캐처를 옮기는 도해', text: ['버튼을 누르지 않고, 노트 순서에 맞춰 캐처를 옮겨 받습니다.'] },
      ],
      controls: [{ keys: ['Space'], action: '일시정지' }, { keys: ['R'], action: '다시 시작' }, { keys: ['Esc'], action: '커서 해제' }],
      settings: '설정에서 낙하 속도, 볼륨, 연습을 조절할 수 있습니다.',
      footer: '낙하 속도와 음악 배속은 별도입니다.\n빈 입력에는 감점이 없습니다.',
    },
  },
  {
    id: 'a-way-out-of-words',
    title: 'A Way Out of Words',
    genre: '언어 해독 퍼즐',
    color: '#9cbeca',
    description: '기억을 잃고 깨어난 연구실에서, 장치에 적힌 낯선 언어를 해독해 출구를 여는 포인트 앤 클릭 퍼즐.\n데모에서는 프롤로그부터 1장 연구실 탈출까지 플레이할 수 있습니다.',
    play: 'https://subir-sh.itch.io/a-way-out-of-words',
    environment: 'PC / 키보드 + 마우스',
    images: [
      { src: 'words-room.webp', size: [1280, 720], alt: '불이 켜진 연구실과 조사할 장치들' },
      { src: 'words-inscription.webp', size: [1280, 720], alt: '램프 스위치의 글자를 골라 연 사전' },
      { src: 'words-spatial.webp', size: [1280, 720], alt: '위치를 나타내는 글자가 붙은 인형과 단자' },
    ],
    steps: ['원형 조사 지점을 누르고, 램프와 스위치를 조작해 글자와 장치의 반응을 비교합니다.', '글자를 드래그한 뒤 사전에 추가하고, 추측한 뜻을 적어 둡니다.', '다른 장치에서 같은 표현이 쓰이는 방식을 비교합니다.\n해독한 문장을 따라 장치를 조작해 출구를 엽니다.'],
    controls: [
      { keys: ['J', 'Tab'], action: '사전 열기' },
      { keys: ['M'], action: '메모 열기' },
      { keys: ['F'], action: '조사 지점 강조' },
      { keys: ['Esc'], action: '메뉴 열기 / 기록 닫기' },
      { keys: ['우클릭', 'Backspace'], action: '방으로 돌아가기' },
      { keys: ['Space', 'Enter'], action: '대화 진행' },
    ],
    tip: '사전에 적은 뜻은 채점되지 않습니다.\n웹판의 사전과 메모에는 영문으로 입력해 주세요.',
  },
  {
    id: 'spells-under-review',
    title: 'Spells Under Review',
    genre: '전술 퍼즐',
    color: '#d6bb7f',
    description: '마도공학 길드의 검증사가 되어 자동 전투 마법의 결함을 찾는 전술 퍼즐.\n모의 전장의 조건을 바꿔, 명세와 다른 동작이 나오는 상황을 만들어 증명하세요.',
    images: [
      { src: 'spells-field.webp', size: [1440, 900], alt: 'Spells Under Review: 격자 전장에서 기사 체력을 편집하는 화면' },
      { src: 'spells-guild.webp', size: [1440, 900], alt: 'Spells Under Review: 검증 의뢰를 선택하는 길드 의뢰판' },
    ],
    steps: ['의뢰에 적힌 마법의 규칙을 읽습니다.', '클릭으로 유닛을 배치하고, 유닛 상세에서 체력이나 진영을 바꿉니다.\n도구 선반에서는 이동, 삭제, 되돌리기를 할 수 있습니다.', '규칙상 대상은 즉시 갱신됩니다.\n화면의 결과 비교를 눌러 실제 대상과 다른지 확인하면 결함을 증명할 수 있습니다.'],
    controls: [],
    tip: '현재 데모에서는 자동 치유 마법의 대상 선택을 검증합니다.',
  },
  {
    id: 'counterflight',
    title: 'CounterFlight',
    genre: '탄막 액션',
    color: '#b1c9c5',
    description: '큐브를 방패이자 투사체로 쓰는 탑다운 탄막 보스전.\n공격을 막거나 피하고, 보스가 코어를 드러내는 순간 큐브를 던지세요.',
    play: 'https://subir-sh.itch.io/counterflight',
    environment: 'PC / 키보드 + 마우스',
    images: [
      { src: 'counterflight-crossfire.webp', size: [960, 540], alt: '탑다운 아레나에서 측면의 파란 탄막과 보스의 붉은 탄이 교차하는 장면' },
      { src: 'counterflight-shockwave.webp', size: [960, 540], alt: '보스에게 던진 큐브와 바닥에 퍼지는 진홍색 충격파' },
    ],
    steps: ['큐브를 들어 탄막과 주황색으로 예고되는 공격을 막습니다.\n진홍색으로 예고되는 공격은 이동하거나 대시해서 피하세요.', '큰 공격이 끝나고 코어가 드러나면 큐브를 던져 큰 피해를 줍니다.\n던진 큐브는 가까이 가서 다시 집을 수 있습니다.'],
    controls: [
      { keys: ['W', 'A', 'S', 'D'], action: '이동 (방향키도 가능)' },
      { keys: ['마우스 이동'], action: '조준' },
      { keys: ['E'], action: '가까운 큐브 집기 / 놓기' },
      { keys: ['좌클릭'], action: '큐브 던지기' },
      { keys: ['Space'], action: '무적 대시' },
      { keys: ['Shift', 'Ctrl'], action: '집중 이동 (둘 중 하나)' },
      { keys: ['Esc'], action: '일시정지 / 계속하기' },
      { keys: ['R'], action: '일시정지나 결과 화면에서 재시작' },
    ],
    tip: '막기, 던지기, 대시는 모두 기력을 씁니다.\n플레이어 발밑의 게이지를 보고 공격 사이에 기력을 회복하세요.',
  },
  {
    id: 'orbital-base',
    title: 'ORBITAL BASE',
    genre: '대전 퍼즐',
    color: '#b9cbd0',
    description: '지뢰찾기의 숫자 규칙으로 판을 만드는 대전 퍼즐.\n손패의 숫자와 코어를 번갈아 놓으며, AI와 혼자 또는 한 화면에서 둘이 플레이할 수 있어요.',
    play: 'https://subir-sh.itch.io/orbital-base',
    images: [
      { src: 'orbital-board.webp', size: [1280, 800], alt: '숫자 타일과 에너지 코어를 배치한 ORBITAL BASE 1인 플레이 화면' },
    ],
    steps: ['손패에서 타일 하나를 골라 빈칸에 놓습니다.', '숫자는 주변에 있어야 하는 코어 수입니다.\n대각선도 포함합니다.', '1인 모드에서는 모든 숫자를 맞출 수 없을 때 내 차례에 불가능을 선언하세요.\n숫자를 맞추면서 마지막 칸을 채워도 이깁니다.'],
    controls: [],
  },
  {
    id: 'petari',
    title: 'Petari',
    genre: 'Windows 메모 앱',
    color: '#e7cf8e',
    description: '할 일이나 메모를 바탕화면에 띄워두는 스티키 노트.\n체크리스트에 할 일을 적고, 끝낸 항목은 그 자리에서 표시할 수 있어요.',
    play: 'https://raw.githubusercontent.com/subir-sh/Petari/main/Petari.exe',
    playLabel: 'Windows용 다운로드',
    download: true,
    manualTitle: '사용 방법',
    images: [
      { src: 'petari-preview.svg', size: [1200, 720], alt: '색이 다른 메모 세 장과 메모 목록을 띄운 Petari 미리보기' },
      { src: 'petari-calendar.webp', size: [1200, 720], alt: '여러 날에 걸친 일정과 완료 표시가 있는 Petari 달력' },
    ],
    steps: ['메모 창의 + 버튼을 눌러 새 메모를 엽니다.', '핀 버튼을 누르면 다른 창 위에 메모를 띄워둘 수 있습니다.', '앱을 다시 열면 열어둔 메모가 같은 자리에 돌아옵니다.'],
    controls: [],
    tip: '메모는 한 장씩 .md로 저장되어 일반 텍스트 편집기에서도 열 수 있습니다.',
  },
];

export function getGame(id) { return games.find(game => game.id === id); }

export function resolvePage(pathname, basePath = '/') {
  if (!pathname.startsWith(basePath)) return { type: 'missing' };
  const path = pathname.slice(basePath.length).replace(/(?:^\/|\/+$)/g, '').replace(/(?:^|\/)index\.html$/, '');
  if (!path) return { type: 'home' };
  if (path === 'about') return { type: 'about' };
  const match = /^games\/([a-z0-9-]+)$/.exec(path);
  const game = match && getGame(match[1]);
  return game ? { type: 'game', game } : { type: 'missing' };
}

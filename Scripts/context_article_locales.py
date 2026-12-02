"""Original practical advice with concise, attributed context-engineering background."""
COPY = {}


def add(locale, title, intro, headings, body, memo, related, disclosure):
    COPY[locale] = dict(title=title, intro=intro, headings=headings.split('|'),
        paragraphs=[s.strip().split('\n\n') for s in body.strip().split('\n---\n')],
        memo=memo.strip(), related=related, disclosure=disclosure)


add('en', '“I already told you”: why does AI miss earlier instructions?',
'A long chat is not a guarantee that every earlier detail will guide the next answer. Keep the current goal and decisions easy to find, and carry a short handoff when you start again.',
'The chat is saved. Is the instruction still in view?|Three things that look like memory|Why adding more text may not help|Stay in this chat or start a new one?|A handoff you can copy|Check that the handoff worked|Sources and scope', '''
You asked for a one-page proposal and later got a five-page draft. Before repeating the entire conversation, restate the current goal and the rule that was missed: “One page. Keep the agreed audience. Shorten the draft without adding sections.” Then check the next result.

A missed instruction does not prove the chat is too long. Conflicting requests, an unclear goal, missing files, or a simple model error can also be involved. There is no universal message count at which you must restart.
---
The visible chat history is the record you can open. The current context is the material supplied to the model for this response. A product's saved memory or project notes are another mechanism. Their inclusion and retrieval depend on the tool; a file existing somewhere does not mean the model has read it.
---
Anthropic describes context as a limited resource and discusses compaction, structured notes, and retrieving relevant information for long tasks. A summary can leave out a detail, and a long input can make relevant information harder to use. This is background on agent design, not proof that every long conversation fails or that every chat product handles history the same way.
---
Continue when the goal is unchanged and a brief correction restores the right direction. Consider a new chat when the goal has changed substantially or old decisions keep competing with new ones. Starting over is not a cure by itself: bring the latest decisions and the actual files or accessible links. Remove obsolete instructions rather than copying every rejected idea.
---
The following is our suggested handoff, not a product command or an official required format. Fill it with the current state, label uncertainty, and remove secrets. “Done” should point to a file, result, or check, so the next assistant can distinguish completed work from a plan.
---
First ask the receiving assistant to restate the goal, constraints, and next step, and to identify anything it cannot access. Correct omissions before giving it a large task. A plausible restatement is not proof of file access: ask it to inspect the relevant material. Review the next small result against the stated constraint, such as one page or a working link.
---
This article is written by no-sleep-pika. The cited Anthropic article supports the context-management background; the proposal example, restart guidance, and handoff below are our practical suggestions. Product memory and file access vary. This is not an endorsement by an AI provider, and pika does not repair a model's memory.
''', '''Goal:
Latest decisions:
Must not change:
Completed work and evidence:
Remaining work / next step:
Relevant files or accessible links:
Unknowns / items not yet checked:
Before starting: restate the goal and constraints; identify missing access.''',
'Two AI agents editing files? Separate their working folders.', 'An independent guide from the maker of no-sleep-pika.')

add('ko', '“아까 말했잖아” — AI는 왜 이전 말을 놓칠까?',
'채팅이 남아 있다고 이전의 모든 조건이 다음 답변에 반영되는 것은 아닙니다. 지금의 목표와 결정을 정리하고, 새 채팅에는 짧은 인계 메모를 가져가세요.',
'기록은 있는데, 왜 조건을 놓칠까요?|기억처럼 보이는 세 가지를 구분하세요|설명을 더 붙이는 것만으로 해결되지 않을 때|같은 채팅을 쓸까, 새로 시작할까?|복사해서 쓰는 인계 메모|인계가 됐는지 작은 결과로 확인하세요|공식 자료와 이 글의 범위', '''
“제안서는 한 페이지로”라고 부탁했는데, 어느새 다섯 페이지짜리 초안이 나왔습니다. 처음부터 모든 설명을 반복하기 전에 현재 목표와 빠진 조건부터 짚어보세요. “한 페이지 분량이야. 합의한 독자는 유지하고, 새 항목을 추가하지 말고 줄여줘.” 다음 결과에서 실제로 지켜졌는지 확인합니다.

조건을 놓쳤다고 반드시 채팅 길이가 원인인 것은 아닙니다. 서로 충돌하는 요청, 불분명한 목표, 빠진 파일, 모델의 실수도 원인일 수 있어요. 몇 번 대화하면 무조건 새 채팅을 열어야 한다는 공통 기준은 없습니다.
---
화면에 보이는 ‘채팅 기록’은 내가 다시 열어볼 수 있는 대화입니다. ‘현재 문맥’은 이번 답변을 만들 때 모델에 제공된 자료이고요. 제품이 따로 저장하는 기억이나 프로젝트 메모는 또 다른 기능입니다. 무엇을 가져와 쓰는지는 도구마다 다릅니다. 파일이 어딘가에 있다는 사실만으로 AI가 읽었다고 볼 수는 없습니다.
---
Anthropic은 문맥을 한정된 자원으로 설명하고, 긴 작업에 요약·구조화된 메모·필요한 자료 가져오기를 활용하는 방법을 소개합니다. 요약 과정에서 세부 조건이 빠지거나, 자료가 길어져 중요한 정보를 활용하기 어려워질 수 있다는 뜻입니다. 모든 긴 대화가 실패한다거나 모든 서비스가 같은 방식으로 기록을 처리한다는 의미는 아닙니다.
---
목표가 같고 짧게 바로잡았을 때 다시 잘 진행된다면 같은 채팅을 이어가도 됩니다. 목표가 크게 바뀌었거나 예전 결정과 새 결정이 계속 섞인다면 새 채팅을 고려하세요. 새로 연다는 사실만으로 해결되지는 않습니다. 최신 결정과 실제 파일 또는 접근 가능한 링크를 함께 전달하고, 폐기한 아이디어는 덜어내세요.
---
아래는 그대로 고쳐 쓸 수 있는 인계 양식입니다. 특정 제품의 명령어나 공식 필수 형식은 아닙니다. 현재 상태만 적고, 모르는 것은 모른다고 표시하며 비밀정보는 빼세요. ‘완료’에는 파일이나 확인 결과를 붙이면 다음 AI가 계획과 실행을 구분하기 쉽습니다.
---
새 채팅에서는 먼저 목표·지켜야 할 조건·다음 할 일을 다시 설명하고, 접근하지 못하는 자료가 있는지 알려달라고 하세요. 빠진 내용부터 바로잡은 뒤 일을 맡깁니다. 그럴듯하게 요약했다고 파일을 읽었다는 증거는 아니므로, 관련 자료도 실제로 확인하게 하세요. 이어서 만든 작은 결과가 한 페이지 분량이나 작동하는 링크 같은 조건을 충족하는지 확인합니다.
---
이 글은 no-sleep-pika 제작자가 작성했습니다. Anthropic 자료는 문맥 관리의 배경을 뒷받침하며, 제안서 사례와 채팅 전환 기준·인계 양식은 이 글의 실용적인 제안입니다. 제품별 기억·파일 접근 방식은 다릅니다. AI 제공자의 공식 추천이 아니며 pika가 모델의 기억을 복구하는 기능을 제공한다는 뜻도 아닙니다.
''', '''목표:
최신 결정:
바꾸면 안 되는 조건:
완료한 일과 확인 근거:
남은 일 / 다음 단계:
관련 파일 또는 접근 가능한 링크:
모르는 내용 / 아직 확인하지 못한 것:
시작 전: 목표와 조건을 다시 설명하고, 접근할 수 없는 자료를 알려줘.''',
'AI 에이전트 둘이 같은 파일을 고치면? 작업 폴더부터 나누세요', 'no-sleep-pika 제작자가 작성한 독립적인 AI 활용 안내입니다.')

add('ja', '「さっき伝えたのに」AIはなぜ前の条件を見落とす？',
'履歴が残っていても、すべての条件が次の回答に反映されるとは限りません。現在の目標と決定を整理し、新しいチャットには短い引き継ぎを渡しましょう。',
'履歴にあるのに条件を忘れる？|「記憶」に見える3つのもの|説明を足すだけでは解決しない理由|同じチャットを続けるか、新しくするか|コピーできる引き継ぎメモ|小さな成果で確かめる|出典と対象範囲', '''
「提案書は1ページ」と頼んだのに5ページになったら、まず現在の条件を言い直しましょう。「対象読者はそのまま、新しい項目を増やさず1ページに縮めて」。その後の結果を確認します。

長さだけが原因とは限りません。矛盾する指示、不明確な目標、見えない資料、モデルの誤りもあり得ます。何回話したら必ず再開する、という共通の回数はありません。
---
チャット履歴は自分が開ける記録、現在の文脈は今回の回答時にモデルへ渡された情報です。製品が保存する記憶やプロジェクトのメモは別の仕組みです。取り込み方は製品によって異なり、ファイルが存在するだけで読まれたとは言えません。
---
Anthropicは文脈を限られた資源と捉え、長い作業で要約、構造化したメモ、必要な情報の取得を活用する方法を説明しています。要約で条件が抜けたり、長い入力で重要な情報を使いにくくなったりする場合があります。すべての長い会話が失敗する、全製品が同じ方式だ、という意味ではありません。
---
目標が同じで短い訂正が効くなら続けて構いません。目標が大きく変わったり、新旧の決定が混ざり続けたりするなら新しいチャットを検討します。ただし再開だけでは解決しません。最新の決定と実際のファイルやアクセス可能なリンクを渡し、却下した案は減らしましょう。
---
以下はこのガイドが提案する書式で、製品のコマンドではありません。現状を書き、不明点を明示し、秘密情報を除きます。「完了」には成果や確認結果を添え、予定と実行済みを区別します。
---
最初に目標、制約、次の作業を説明し直してもらい、アクセスできない資料を尋ねます。自然な要約だけでは資料を読んだ証拠になりません。資料の確認を依頼し、続く小さな成果が1ページなどの条件を満たすか確かめましょう。
---
no-sleep-pikaによる独立した記事です。Anthropic資料は文脈管理の背景を支え、事例や引き継ぎ書式は本記事の提案です。製品ごとに挙動は異なります。AI提供者の推薦ではなく、pikaがモデルの記憶を修復するという意味でもありません。
''', '''目標：
最新の決定：
変更しない条件：
完了した作業と根拠：
残作業／次の一歩：
関連ファイルまたはアクセス可能なリンク：
不明点／未確認事項：
開始前に目標と条件を説明し直し、アクセスできない資料を教えてください。''',
'2つのAIが同じファイルを編集？作業フォルダを分けよう', 'no-sleep-pikaの開発者による独立したAI活用ガイドです。')

add('zh-CN', '“我刚才说过了”：AI 为什么漏掉前面的要求？',
'聊天记录还在，不代表每个旧要求都会用于下一次回答。整理当前目标和决定，换聊天时带上一份简短交接说明。',
'记录还在，条件怎么丢了？|分清三种“记忆”|为什么加更多文字未必有用|继续聊，还是新开聊天？|可复制的交接模板|用一个小结果检查交接|资料与范围', '''
你要的是一页提案，AI却写了五页。先重申当前要求：“保持约定的读者，不增加新章节，缩成一页。”再检查结果，不必立即重贴全部对话。

原因不一定是对话太长，也可能是指令冲突、目标不清、缺少文件或模型出错。不存在聊到固定次数就必须重开的通用规则。
---
聊天记录是你能打开的历史；当前上下文是生成这次回答时提供给模型的信息；产品保存的记忆或项目笔记则是另一种机制。读取方式因工具而异。文件存在，不等于AI已经读过。
---
Anthropic把上下文视为有限资源，介绍了摘要、结构化笔记和按需获取信息等方法。摘要可能漏掉细节，过长的输入也可能让重要信息难以利用。这不代表所有长对话都会失败，或所有产品都以相同方式处理历史。
---
目标没变、简短纠正就能恢复方向时，可以继续。目标明显变化，或新旧决定反复混杂时，可以考虑新聊天。但重开本身不是解决办法：要带上最新决定、实际文件或可访问链接，并删去已放弃的方案。
---
以下是本文建议的模板，不是产品命令。填写当前状态，明确未知项，删去秘密信息。“完成”要附成果或检查依据，避免把计划当成已经执行。
---
先让接手的AI复述目标、限制和下一步，指出无法访问的材料。流畅的复述不能证明文件已被读取。让它检查相关资料，再用一个小结果确认是否满足一页篇幅等条件。
---
本文由no-sleep-pika制作方撰写。Anthropic资料用于解释上下文管理，示例和交接模板是本文建议。产品行为各不相同；这不是AI厂商的推荐，也不表示pika可以修复模型记忆。
''', '''目标：
最新决定：
不能更改的条件：
已完成的工作及证据：
剩余工作／下一步：
相关文件或可访问链接：
未知内容／尚未检查的事项：
开始前请复述目标和限制，并指出无法访问的材料。''',
'两个AI同时改文件？先分开工作文件夹', 'no-sleep-pika制作方撰写的独立AI使用指南。')

add('zh-TW', '「我剛才說過了」：AI 為什麼漏掉前面的要求？',
'聊天紀錄還在，不代表每個舊要求都會用於下一次回答。整理目前的目標與決定，換聊天室時帶上一份簡短交接說明。',
'紀錄還在，條件怎麼不見了？|分清三種「記憶」|為什麼增加文字未必有用|繼續聊，還是開新對話？|可以複製的交接範本|用一個小成果確認交接|資料與範圍', '''
你要的是一頁提案，AI卻寫了五頁。先重申目前要求：「維持約定的讀者，不加新章節，縮成一頁。」再檢查結果，不必立刻重貼全部對話。

原因不一定是對話太長，也可能是指令衝突、目標不清、缺少檔案或模型出錯。沒有聊到固定次數就一定要重開的通用規則。
---
聊天紀錄是你能開啟的歷史；目前的上下文是產生這次回答時提供給模型的資訊；產品保存的記憶或專案筆記是另一種機制。讀取方式依工具而異。檔案存在，不等於AI已經讀過。
---
Anthropic將上下文視為有限資源，介紹摘要、結構化筆記與按需取得資訊的方法。摘要可能漏掉細節，較長的輸入也可能讓重要資訊難以運用。這不代表所有長對話都會失敗，也不代表所有產品都用相同方式處理歷史。
---
目標沒變、簡短修正就能回到正軌時，可以繼續。目標大幅改變，或新舊決定反覆混雜時，可考慮新對話。但重開本身不是解方：帶上最新決定、實際檔案或可存取連結，並移除已放棄的方案。
---
以下是本文建議的範本，不是產品指令。填入目前狀態，標明未知項，刪去機密資訊。「完成」要附成果或檢查依據，避免把計畫誤當成已經執行。
---
先請接手的AI重述目標、限制與下一步，指出無法存取的資料。流暢的重述不能證明已讀取檔案。請它檢查相關資料，再用一個小成果確認是否符合一頁篇幅等條件。
---
本文由no-sleep-pika製作方撰寫。Anthropic資料用於說明上下文管理，案例與交接範本是本文建議。各產品行為不同；這不是AI業者的推薦，也不表示pika能修復模型記憶。
''', '''目標：
最新決定：
不可更改的條件：
已完成的工作與證據：
剩餘工作／下一步：
相關檔案或可存取連結：
未知內容／尚未確認的事項：
開始前請重述目標與限制，並指出無法存取的資料。''',
'兩個AI同時改檔案？先分開工作資料夾', 'no-sleep-pika製作方撰寫的獨立AI使用指南。')

add('es', '«Ya te lo dije»: ¿por qué la IA pasa por alto instrucciones anteriores?',
'Guardar una conversación no garantiza que cada detalle guíe la siguiente respuesta. Resume el objetivo actual y lleva una nota de traspaso al abrir otro chat.',
'El historial está ahí, ¿y la condición?|Tres cosas que parecen memoria|Más texto no siempre ayuda|¿Seguir o abrir otro chat?|Una nota que puedes copiar|Comprueba el traspaso con un resultado pequeño|Fuentes y alcance', '''
Pediste una propuesta de una página y recibiste cinco. Repite primero la condición actual: «Mantén el público acordado y reduce a una página sin añadir secciones». Después revisa el resultado.

La longitud no es la única explicación: puede haber instrucciones contradictorias, un objetivo ambiguo, archivos ausentes o un error del modelo. No hay un número universal de mensajes que obligue a reiniciar.
---
El historial visible es el registro que puedes abrir. El contexto actual es la información entregada al modelo para esta respuesta. La memoria guardada o las notas del proyecto son mecanismos distintos y dependen del producto. Que exista un archivo no significa que la IA lo haya leído.
---
Anthropic describe el contexto como un recurso limitado y propone resúmenes, notas estructuradas y recuperación de información pertinente. Un resumen puede omitir detalles y un texto largo puede dificultar su uso. No implica que todos los chats largos fallen ni que todos los productos traten el historial igual.
---
Continúa si el objetivo sigue igual y una corrección breve funciona. Considera otro chat si el objetivo cambió mucho o se mezclan decisiones viejas y nuevas. Reiniciar no basta: lleva las decisiones vigentes y los archivos o enlaces accesibles; descarta ideas abandonadas.
---
Esta plantilla es una sugerencia nuestra, no un comando del producto. Escribe el estado actual, señala incertidumbres y elimina secretos. Acompaña «terminado» con un archivo o una comprobación para distinguir planes y trabajo ejecutado.
---
Pide al nuevo asistente que reformule objetivo, límites y siguiente paso, e indique qué material no puede abrir. Un resumen convincente no demuestra acceso a los archivos. Pídele que los revise y comprueba un resultado pequeño frente a la condición de una página, por ejemplo.
---
Guía independiente de no-sleep-pika. La fuente de Anthropic respalda la explicación del contexto; los ejemplos y la plantilla son propuestas editoriales. El comportamiento depende del producto. No implica respaldo del proveedor ni que pika repare la memoria del modelo.
''', '''Objetivo:
Decisiones vigentes:
Condiciones que no deben cambiar:
Trabajo terminado y pruebas:
Trabajo pendiente / siguiente paso:
Archivos o enlaces accesibles:
Dudas / puntos sin comprobar:
Antes de empezar: reformula objetivo y límites e indica qué material no puedes abrir.''',
'¿Dos agentes editan archivos? Separa sus carpetas de trabajo.', 'Guía independiente del creador de no-sleep-pika.')

add('fr', '« Je te l’ai déjà dit » : pourquoi l’IA oublie-t-elle une consigne ?',
'Un historique conservé ne garantit pas que chaque détail guide la réponse suivante. Clarifiez l’objectif actuel et préparez une courte note avant de changer de conversation.',
'L’historique est là, mais la consigne ?|Trois notions derrière le mot mémoire|Ajouter du texte ne suffit pas toujours|Continuer ou ouvrir une nouvelle conversation ?|Une note de transmission à copier|Vérifier avec un petit résultat|Sources et portée', '''
Vous demandez une proposition d’une page et en recevez cinq. Rappelez d’abord la contrainte : « Garde le public convenu et réduis à une page sans ajouter de sections. » Vérifiez ensuite le résultat.

La longueur n’est pas forcément la cause : consignes contradictoires, objectif flou, fichiers manquants ou erreur du modèle sont aussi possibles. Aucun nombre universel de messages n’impose de recommencer.
---
L’historique visible est le registre que vous pouvez ouvrir. Le contexte actuel est l’information fournie au modèle pour cette réponse. La mémoire enregistrée ou les notes de projet sont d’autres mécanismes, variables selon le produit. Un fichier existant n’est pas forcément un fichier lu.
---
Anthropic présente le contexte comme une ressource limitée et décrit résumés, notes structurées et récupération des informations utiles. Un résumé peut perdre un détail, et un long contenu compliquer son exploitation. Cela ne signifie ni que tout long échange échoue, ni que tous les produits gèrent l’historique de la même façon.
---
Continuez si le but est inchangé et qu’une courte correction suffit. Envisagez un nouveau chat si le but change beaucoup ou si anciennes et nouvelles décisions se mélangent. Repartir ne suffit pas : fournissez les décisions actuelles, les vrais fichiers ou des liens accessibles, en écartant les pistes abandonnées.
---
Ce modèle est une suggestion de cet article, pas une commande du produit. Notez l’état actuel, les incertitudes, et retirez les secrets. Reliez « terminé » à un fichier ou à une vérification pour distinguer intention et réalisation.
---
Demandez au nouvel assistant de reformuler objectif, contraintes et prochaine étape, et de signaler les documents inaccessibles. Un résumé convaincant ne prouve pas l’accès aux fichiers. Faites vérifier les documents, puis un petit résultat concret, comme le respect d’une page.
---
Article indépendant de no-sleep-pika. Anthropic étaye l’explication du contexte ; exemples et modèle sont nos suggestions. Les fonctions varient selon le produit. Aucune recommandation du fournisseur n’est sous-entendue, et pika ne répare pas la mémoire du modèle.
''', '''Objectif :
Dernières décisions :
Contraintes à conserver :
Travail terminé et éléments de preuve :
Travail restant / prochaine étape :
Fichiers ou liens accessibles :
Inconnues / points non vérifiés :
Avant de commencer : reformule l’objectif et les contraintes, puis signale les accès manquants.''',
'Deux agents modifient les mêmes fichiers ? Séparez leurs dossiers.', 'Un guide indépendant du créateur de no-sleep-pika.')

add('de', '„Das habe ich doch gesagt“: Warum übersieht KI frühere Vorgaben?',
'Ein gespeicherter Chat garantiert nicht, dass jedes Detail die nächste Antwort prägt. Halte aktuelle Ziele fest und nimm beim Wechsel eine kurze Übergabe mit.',
'Der Verlauf ist da – die Vorgabe auch?|Drei verschiedene Arten von „Gedächtnis“|Mehr Text hilft nicht immer|Weiterreden oder neu anfangen?|Eine Übergabe zum Kopieren|Mit einem kleinen Ergebnis prüfen|Quellen und Geltungsbereich', '''
Du wolltest einen einseitigen Vorschlag und bekommst fünf Seiten. Wiederhole zuerst die aktuelle Vorgabe: „Behalte die vereinbarte Zielgruppe und kürze ohne neue Abschnitte auf eine Seite.“ Prüfe dann das Ergebnis.

Die Länge muss nicht schuld sein. Widersprüche, unklare Ziele, fehlende Dateien oder Modellfehler kommen ebenfalls infrage. Es gibt keine allgemeine Zahl von Nachrichten, nach der ein Neustart nötig ist.
---
Der sichtbare Verlauf ist das Protokoll, das du öffnen kannst. Der aktuelle Kontext ist das Material für diese Antwort. Gespeicherte Erinnerungen oder Projektnotizen sind weitere, produktabhängige Mechanismen. Eine vorhandene Datei ist nicht automatisch eine gelesene Datei.
---
Anthropic beschreibt Kontext als begrenzte Ressource und behandelt Zusammenfassungen, strukturierte Notizen und gezieltes Abrufen von Informationen. Zusammenfassungen können Details verlieren; lange Eingaben können wichtige Informationen schwerer nutzbar machen. Das bedeutet nicht, dass jeder lange Chat scheitert oder alle Produkte gleich arbeiten.
---
Bleibe im Chat, wenn das Ziel gleich bleibt und eine kurze Korrektur hilft. Erwäge einen neuen, wenn sich das Ziel stark ändert oder alte und neue Entscheidungen durcheinandergeraten. Ein Neustart allein hilft nicht: Übergib aktuelle Entscheidungen und echte Dateien oder zugängliche Links, ohne verworfene Ideen mitzuschleppen.
---
Die Vorlage ist unser Vorschlag, kein Produktbefehl. Beschreibe den Istzustand, kennzeichne Unbekanntes und entferne Geheimnisse. Verknüpfe „erledigt“ mit einer Datei oder Prüfung, damit Planung und Ausführung unterscheidbar bleiben.
---
Lass Ziel, Grenzen und nächsten Schritt wiedergeben und fehlenden Zugriff nennen. Eine plausible Zusammenfassung beweist keinen Dateizugriff. Lass die Unterlagen tatsächlich prüfen und kontrolliere danach ein kleines Ergebnis, etwa den Umfang von einer Seite.
---
Unabhängiger Beitrag von no-sleep-pika. Anthropic belegt den Hintergrund; Beispiele und Vorlage sind unsere Vorschläge. Produktfunktionen unterscheiden sich. Dies ist keine Empfehlung eines KI-Anbieters, und pika repariert kein Modellgedächtnis.
''', '''Ziel:
Aktuelle Entscheidungen:
Unveränderliche Vorgaben:
Erledigte Arbeit und Nachweise:
Offene Arbeit / nächster Schritt:
Dateien oder zugängliche Links:
Unbekanntes / noch nicht geprüft:
Vor dem Start: Ziel und Grenzen wiedergeben und fehlende Zugriffe nennen.''',
'Zwei KI-Agenten bearbeiten Dateien? Trenne ihre Arbeitsordner.', 'Ein unabhängiger Leitfaden des Herstellers von no-sleep-pika.')

add('pt-BR', '“Eu já disse isso”: por que a IA perde instruções anteriores?',
'O histórico salvo não garante que cada detalhe oriente a próxima resposta. Organize o objetivo atual e leve uma nota curta ao começar outra conversa.',
'O histórico existe, mas e a instrução?|Três coisas que parecem memória|Mais texto nem sempre resolve|Continuar ou abrir outra conversa?|Uma passagem de contexto para copiar|Confira com um resultado pequeno|Fontes e escopo', '''
Você pediu uma proposta de uma página e recebeu cinco. Primeiro repita a condição atual: “Mantenha o público combinado e reduza para uma página sem acrescentar seções”. Depois confira o resultado.

O tamanho da conversa não é necessariamente a causa. Instruções conflitantes, objetivo vago, arquivos ausentes ou erro do modelo também podem explicar. Não existe um número universal de mensagens para recomeçar.
---
O histórico visível é o registro que você pode abrir. O contexto atual é o material fornecido ao modelo para esta resposta. Memórias salvas e notas de projeto são outros mecanismos, que variam conforme o produto. Um arquivo existir não significa que a IA o leu.
---
A Anthropic descreve contexto como recurso limitado e aborda resumos, notas estruturadas e busca de informações relevantes. Um resumo pode perder detalhes; uma entrada extensa pode dificultar o uso do que importa. Isso não significa que toda conversa longa falhe ou que todos os produtos processem o histórico da mesma forma.
---
Continue quando o objetivo não mudou e uma correção curta funciona. Considere outra conversa se o objetivo mudou muito ou decisões antigas se misturam às novas. Recomeçar sozinho não resolve: leve decisões atuais, arquivos reais ou links acessíveis e retire ideias descartadas.
---
Este modelo é uma sugestão nossa, não um comando de produto. Registre o estado atual, indique incertezas e retire segredos. Associe “concluído” a um arquivo ou verificação para distinguir planos de execução.
---
Peça ao novo assistente que repita objetivo, restrições e próximo passo, apontando materiais inacessíveis. Um resumo convincente não prova acesso aos arquivos. Solicite a leitura deles e confira um resultado pequeno, como respeitar uma página.
---
Artigo independente de no-sleep-pika. A fonte sustenta a explicação do contexto; exemplos e modelo são sugestões nossas. As funções variam por produto. Não há endosso do fornecedor, e pika não recupera a memória de modelos.
''', '''Objetivo:
Decisões atuais:
Condições que não podem mudar:
Trabalho concluído e evidências:
Pendências / próximo passo:
Arquivos ou links acessíveis:
Dúvidas / pontos não verificados:
Antes de começar: repita objetivo e restrições e indique os acessos que faltam.''',
'Dois agentes editando arquivos? Separe as pastas de trabalho.', 'Guia independente do criador de no-sleep-pika.')

add('ru', '«Я уже говорил»: почему ИИ пропускает прежние указания?',
'Сохранённый чат не гарантирует, что каждая деталь повлияет на следующий ответ. Зафиксируйте текущую цель и подготовьте короткую передачу задачи для нового чата.',
'История есть, а условие потерялось?|Три разных вида «памяти»|Почему больше текста не всегда лучше|Продолжать чат или открыть новый?|Шаблон передачи задачи|Проверьте на небольшом результате|Источники и границы', '''
Вы просили предложение на одну страницу, а получили пять. Сначала повторите условие: «Сохрани согласованную аудиторию и сократи до страницы без новых разделов». Затем проверьте результат.

Длина разговора не обязательно виновата. Возможны противоречивые указания, неясная цель, недоступные файлы или ошибка модели. Универсального числа сообщений, после которого нужен новый чат, нет.
---
Видимая история — запись, которую вы можете открыть. Текущий контекст — материал, переданный модели для этого ответа. Сохранённая память и заметки проекта — другие механизмы, зависящие от продукта. Наличие файла не означает, что ИИ его прочитал.
---
Anthropic рассматривает контекст как ограниченный ресурс и описывает сжатие, структурированные заметки и получение нужных сведений. В кратком изложении могут теряться детали, а длинный ввод может затруднять использование важного. Это не значит, что любой длинный чат провалится или все продукты обрабатывают историю одинаково.
---
Продолжайте, если цель прежняя и короткая поправка помогает. Новый чат полезно рассмотреть при существенной смене цели или путанице старых и новых решений. Сам перезапуск не решает проблему: передайте актуальные решения и реальные файлы либо доступные ссылки, убрав отвергнутые идеи.
---
Этот шаблон — наш совет, а не команда продукта. Укажите текущее состояние, неизвестное и уберите секреты. Подкрепляйте «готово» файлом или проверкой, чтобы отличать план от выполненной работы.
---
Попросите нового помощника повторить цель, ограничения и следующий шаг, указав недоступные материалы. Убедительный пересказ не доказывает чтение файлов. Попросите проверить источники и оцените небольшой результат: например, соблюдён ли объём в одну страницу.
---
Независимая статья no-sleep-pika. Материал Anthropic подтверждает объяснение контекста; примеры и шаблон — наши рекомендации. Возможности продуктов различаются. Это не рекомендация поставщика ИИ, и pika не восстанавливает память модели.
''', '''Цель:
Актуальные решения:
Что нельзя менять:
Выполненная работа и подтверждения:
Оставшиеся задачи / следующий шаг:
Файлы или доступные ссылки:
Неизвестное / ещё не проверенное:
До начала повтори цель и ограничения и укажи недоступные материалы.''',
'Два ИИ редактируют файлы? Разделите рабочие папки.', 'Независимое руководство от создателя no-sleep-pika.')

add('id', '“Tadi sudah saya bilang”: mengapa AI melewatkan instruksi lama?',
'Riwayat yang tersimpan tidak menjamin setiap detail dipakai pada jawaban berikutnya. Ringkas tujuan terkini dan bawa catatan serah terima saat membuka chat baru.',
'Riwayat ada, tetapi syaratnya terlewat?|Tiga hal yang tampak seperti ingatan|Menambah teks belum tentu membantu|Lanjutkan atau buka chat baru?|Catatan yang bisa disalin|Periksa lewat hasil kecil|Sumber dan cakupan', '''
Anda meminta proposal satu halaman, tetapi mendapat lima. Tegaskan dulu syarat terkini: “Pertahankan pembaca yang disepakati dan ringkas jadi satu halaman tanpa bagian baru.” Lalu periksa hasilnya.

Panjang chat belum tentu penyebabnya. Instruksi bertentangan, tujuan kabur, berkas tak tersedia, atau kesalahan model juga mungkin. Tidak ada jumlah pesan universal yang mengharuskan mulai ulang.
---
Riwayat chat adalah catatan yang dapat Anda buka. Konteks saat ini adalah bahan yang diberikan kepada model untuk jawaban ini. Ingatan tersimpan dan catatan proyek adalah mekanisme lain yang bergantung pada produk. Adanya berkas tidak berarti AI sudah membacanya.
---
Anthropic membahas konteks sebagai sumber daya terbatas serta penggunaan ringkasan, catatan terstruktur, dan pengambilan informasi yang relevan. Ringkasan bisa kehilangan detail; masukan panjang dapat membuat informasi penting sulit digunakan. Ini tidak berarti semua chat panjang gagal atau semua produk mengolah riwayat dengan cara sama.
---
Lanjutkan jika tujuan tetap dan koreksi singkat membantu. Pertimbangkan chat baru jika tujuan banyak berubah atau keputusan lama terus bercampur dengan yang baru. Mulai ulang saja tidak cukup: sertakan keputusan terkini, berkas asli atau tautan yang dapat diakses, dan buang ide yang ditolak.
---
Templat berikut adalah saran kami, bukan perintah produk. Isi keadaan terkini, tandai yang belum diketahui, dan hapus rahasia. Sertakan berkas atau pemeriksaan untuk klaim “selesai” agar rencana berbeda dari pekerjaan yang benar-benar dilakukan.
---
Minta asisten baru mengulang tujuan, batasan, dan langkah selanjutnya serta menyebut bahan yang tidak dapat diakses. Ringkasan yang meyakinkan bukan bukti bahwa berkas telah dibaca. Minta pemeriksaan bahan, lalu nilai hasil kecil terhadap syarat seperti panjang satu halaman.
---
Artikel independen no-sleep-pika. Sumber Anthropic mendukung latar konteks; contoh dan templat adalah saran editorial kami. Perilaku produk berbeda. Ini bukan dukungan penyedia AI dan pika tidak memperbaiki ingatan model.
''', '''Tujuan:
Keputusan terkini:
Syarat yang tidak boleh diubah:
Pekerjaan selesai dan buktinya:
Pekerjaan tersisa / langkah berikut:
Berkas atau tautan yang dapat diakses:
Hal yang belum diketahui / diperiksa:
Sebelum mulai: ulangi tujuan dan batasan serta sebutkan akses yang belum tersedia.''',
'Dua agen AI mengedit berkas? Pisahkan folder kerjanya.', 'Panduan independen dari pembuat no-sleep-pika.')

add('vi', '“Tôi đã nói rồi mà”: vì sao AI bỏ sót yêu cầu trước đó?',
'Lịch sử còn lưu không bảo đảm mọi chi tiết sẽ được dùng trong câu trả lời tiếp theo. Hãy chốt mục tiêu hiện tại và mang theo ghi chú bàn giao khi mở chat mới.',
'Lịch sử còn đó, sao yêu cầu bị bỏ sót?|Ba thứ trông giống trí nhớ|Thêm chữ chưa chắc giải quyết được|Tiếp tục hay mở chat mới?|Mẫu bàn giao có thể sao chép|Kiểm tra bằng một kết quả nhỏ|Nguồn và phạm vi', '''
Bạn yêu cầu đề xuất một trang nhưng nhận được năm trang. Trước hết hãy nhắc lại: “Giữ đối tượng đọc đã thống nhất, rút còn một trang và không thêm mục mới.” Sau đó kiểm tra kết quả.

Độ dài chưa chắc là nguyên nhân. Chỉ dẫn mâu thuẫn, mục tiêu mơ hồ, thiếu tệp hoặc lỗi của mô hình cũng có thể xảy ra. Không có số lượt nhắn cố định buộc mọi người phải mở chat mới.
---
Lịch sử là bản ghi bạn có thể mở. Ngữ cảnh hiện tại là thông tin được đưa cho mô hình để tạo câu trả lời này. Bộ nhớ lưu riêng hoặc ghi chú dự án là cơ chế khác, tùy sản phẩm. Tệp tồn tại không có nghĩa AI đã đọc nó.
---
Anthropic xem ngữ cảnh là tài nguyên hữu hạn và đề cập đến tóm tắt, ghi chú có cấu trúc, truy xuất thông tin liên quan. Tóm tắt có thể bỏ mất chi tiết; đầu vào dài có thể khiến thông tin quan trọng khó được sử dụng. Không có nghĩa mọi cuộc trò chuyện dài đều thất bại hay các sản phẩm xử lý lịch sử giống nhau.
---
Cứ tiếp tục nếu mục tiêu không đổi và sửa ngắn gọn là đủ. Cân nhắc chat mới khi mục tiêu đổi nhiều hoặc quyết định cũ lẫn với mới. Mở lại không tự giải quyết: hãy gửi quyết định mới nhất, tệp thật hoặc liên kết truy cập được, bỏ ý tưởng đã loại.
---
Đây là mẫu đề xuất của bài viết, không phải lệnh của sản phẩm. Ghi trạng thái hiện tại, đánh dấu điều chưa biết và bỏ thông tin bí mật. Gắn “hoàn thành” với tệp hoặc kết quả kiểm tra để phân biệt kế hoạch với việc đã làm.
---
Yêu cầu trợ lý mới nhắc lại mục tiêu, giới hạn, bước tiếp theo và tài liệu không truy cập được. Tóm tắt nghe hợp lý không chứng minh đã đọc tệp. Hãy yêu cầu kiểm tra tài liệu và xem một kết quả nhỏ có đáp ứng điều kiện như một trang hay không.
---
Bài độc lập của no-sleep-pika. Nguồn Anthropic hỗ trợ phần giải thích ngữ cảnh; ví dụ và mẫu là đề xuất của chúng tôi. Cách hoạt động tùy sản phẩm. Đây không phải khuyến nghị của nhà cung cấp AI và pika không khôi phục trí nhớ mô hình.
''', '''Mục tiêu:
Quyết định mới nhất:
Điều kiện không được thay đổi:
Việc đã hoàn thành và bằng chứng:
Việc còn lại / bước tiếp theo:
Tệp hoặc liên kết truy cập được:
Điều chưa biết / chưa kiểm tra:
Trước khi bắt đầu: nhắc lại mục tiêu, giới hạn và chỉ ra tài liệu không truy cập được.''',
'Hai AI cùng sửa tệp? Hãy tách thư mục làm việc.', 'Hướng dẫn độc lập từ nhà phát triển no-sleep-pika.')

add('hi', '“मैंने पहले ही बताया था”: AI पुरानी शर्त क्यों भूल जाता है?',
'चैट का इतिहास सुरक्षित होने का अर्थ यह नहीं कि हर बात अगले उत्तर में इस्तेमाल होगी। मौजूदा लक्ष्य साफ करें और नई चैट में छोटा हस्तांतरण नोट दें।',
'इतिहास है, फिर शर्त क्यों छूटी?|याददाश्त जैसी दिखने वाली तीन चीजें|ज़्यादा लिखना हमेशा मदद नहीं करता|इसी चैट में रहें या नई खोलें?|कॉपी करने योग्य हस्तांतरण नोट|छोटे नतीजे से जाँचें|स्रोत और दायरा', '''
आपने एक पन्ने का प्रस्ताव माँगा, लेकिन पाँच पन्ने मिले। पहले शर्त दोहराएँ: “तय पाठक वही रहें; नया खंड जोड़े बिना इसे एक पन्ने में छोटा करो।” फिर अगला नतीजा देखें।

कारण केवल लंबी चैट नहीं होता। विरोधी निर्देश, अस्पष्ट लक्ष्य, अनुपलब्ध फ़ाइल या मॉडल की गलती भी संभव है। संदेशों की ऐसी कोई तय संख्या नहीं जिसके बाद हर चैट फिर शुरू करनी पड़े।
---
दिखने वाला इतिहास वह रिकॉर्ड है जिसे आप खोल सकते हैं। मौजूदा संदर्भ वह सामग्री है जो इस उत्तर के लिए मॉडल को दी गई है। उत्पाद की सहेजी याददाश्त या परियोजना नोट अलग व्यवस्था हैं। उनका इस्तेमाल उत्पाद पर निर्भर है। फ़ाइल मौजूद होने का अर्थ यह नहीं कि AI ने उसे पढ़ लिया।
---
Anthropic संदर्भ को सीमित संसाधन मानता है और सारांश, व्यवस्थित नोट तथा ज़रूरी जानकारी खोजने के तरीके बताता है। सारांश में बारीक शर्त छूट सकती है; लंबी सामग्री में अहम बात का इस्तेमाल कठिन हो सकता है। इसका अर्थ यह नहीं कि हर लंबी चैट विफल होगी या सभी उत्पाद इतिहास एक जैसे सँभालते हैं।
---
लक्ष्य वही हो और छोटी सुधार-सूचना से काम चल जाए तो जारी रखें। लक्ष्य बहुत बदल जाए या पुराने और नए फैसले मिलते रहें तो नई चैट पर विचार करें। केवल फिर शुरू करना समाधान नहीं: नए फैसले, वास्तविक फ़ाइल या खुलने वाले लिंक दें और रद्द विचार हटाएँ।
---
नीचे दिया प्रारूप हमारा सुझाव है, उत्पाद का आदेश नहीं। वर्तमान स्थिति लिखें, अनजान बातें बताएँ और गोपनीय जानकारी हटाएँ। “पूरा” के साथ फ़ाइल या जाँच का प्रमाण दें ताकि योजना और किए गए काम अलग रहें।
---
नए सहायक से लक्ष्य, सीमाएँ और अगला कदम दोहराने तथा अनुपलब्ध सामग्री बताने को कहें। अच्छा सारांश फ़ाइल पढ़ने का प्रमाण नहीं है। सामग्री की जाँच करवाएँ और छोटे नतीजे में देखें कि एक पन्ने जैसी शर्त पूरी हुई या नहीं।
---
यह no-sleep-pika का स्वतंत्र लेख है। Anthropic का स्रोत संदर्भ की पृष्ठभूमि देता है; उदाहरण और प्रारूप हमारे सुझाव हैं। उत्पादों का व्यवहार अलग है। यह AI प्रदाता की अनुशंसा नहीं और pika मॉडल की याददाश्त ठीक नहीं करता।
''', '''लक्ष्य:
नवीनतम फैसले:
न बदलने वाली शर्तें:
पूरा काम और प्रमाण:
बाकी काम / अगला कदम:
संबंधित फ़ाइल या खुलने वाले लिंक:
अनजान बातें / अभी न जाँचे गए बिंदु:
शुरू करने से पहले: लक्ष्य और सीमाएँ दोहराएँ, अनुपलब्ध सामग्री बताएँ।''',
'दो AI एक ही फ़ाइल बदल रहे हैं? काम के फ़ोल्डर अलग करें।', 'no-sleep-pika के निर्माता की स्वतंत्र AI मार्गदर्शिका।')

add('ar', '«لقد قلت ذلك من قبل»: لماذا يفوّت الذكاء الاصطناعي التعليمات السابقة؟',
'بقاء المحادثة محفوظة لا يضمن استخدام كل تفاصيلها في الرد التالي. حدّد الهدف الحالي وانقل مذكرة قصيرة عند بدء محادثة جديدة.',
'السجل موجود، فأين الشرط؟|ثلاثة أشياء تبدو كأنها ذاكرة|لماذا لا تفيد إضافة النص دائمًا؟|هل تواصل أم تبدأ محادثة جديدة؟|مذكرة تسليم قابلة للنسخ|تحقّق بنتيجة صغيرة|المصادر والنطاق', '''
طلبت مقترحًا من صفحة واحدة فحصلت على خمس. أعد توضيح الشرط أولًا: «حافظ على الجمهور المتفق عليه واختصر إلى صفحة دون إضافة أقسام». ثم افحص النتيجة التالية.

طول المحادثة ليس السبب الوحيد المحتمل؛ قد تتعارض التعليمات أو يغيب ملف أو يلتبس الهدف أو يخطئ النموذج. لا يوجد عدد موحّد من الرسائل يفرض بدء محادثة جديدة.
---
السجل المرئي هو ما يمكنك فتحه. السياق الحالي هو المعلومات المقدمة للنموذج لإنتاج هذا الرد. الذاكرة المحفوظة وملاحظات المشروع آليات أخرى تختلف حسب المنتج. وجود ملف لا يعني أن النموذج قرأه.
---
تصف Anthropic السياق بأنه مورد محدود، وتناقش التلخيص والملاحظات المنظمة وجلب المعلومات ذات الصلة. قد يُسقط الملخص تفاصيل، وقد يصعب استخدام المهم وسط مدخل طويل. هذا لا يعني أن كل محادثة طويلة تفشل أو أن المنتجات تعالج السجل بالطريقة نفسها.
---
واصل إذا بقي الهدف نفسه وأفاد تصحيح قصير. فكّر في محادثة جديدة إذا تغيّر الهدف كثيرًا أو اختلطت القرارات القديمة بالجديدة. البدء من جديد وحده لا يكفي: انقل القرارات الحالية والملفات الفعلية أو الروابط المتاحة، واحذف الأفكار المرفوضة.
---
هذا القالب اقتراح من المقال، وليس أمرًا خاصًا بمنتج. اكتب الحالة الحالية، وبيّن المجهول، واحذف الأسرار. اربط «مكتمل» بملف أو نتيجة فحص حتى لا تختلط الخطة بالعمل المنفذ.
---
اطلب من المساعد الجديد إعادة صياغة الهدف والقيود والخطوة التالية وتحديد المواد التي لا يستطيع الوصول إليها. الملخص المقنع لا يثبت قراءة الملفات. اطلب فحصها، ثم راجع نتيجة صغيرة وفق شرط مثل الاكتفاء بصفحة واحدة.
---
مقال مستقل من no-sleep-pika. تدعم مادة Anthropic شرح السياق؛ الأمثلة والقالب اقتراحات تحريرية منا. تختلف وظائف المنتجات. لا توجد تزكية من مزود ذكاء اصطناعي، ولا يصلح pika ذاكرة النموذج.
''', '''الهدف:
أحدث القرارات:
الشروط التي لا يجب تغييرها:
العمل المكتمل وأدلته:
العمل المتبقي / الخطوة التالية:
الملفات أو الروابط المتاحة:
المجهول / ما لم يُفحص بعد:
قبل البدء: أعد صياغة الهدف والقيود وحدد المواد التي لا تستطيع الوصول إليها.''',
'وكيلان يعدّلان الملفات؟ افصل مجلدات العمل.', 'دليل مستقل من مطوّر no-sleep-pika.')

add('th', '“บอกไปแล้วไง” ทำไม AI ถึงพลาดเงื่อนไขก่อนหน้า?',
'ประวัติแชตที่ยังอยู่ไม่ได้รับประกันว่าทุกรายละเอียดจะถูกใช้ในคำตอบถัดไป สรุปเป้าหมายปัจจุบันและส่งบันทึกสั้น ๆ เมื่อเริ่มแชตใหม่',
'ประวัติยังอยู่ แล้วเงื่อนไขหายไปไหน?|แยกสามสิ่งที่ดูเหมือนความจำ|เพิ่มข้อความอาจไม่ช่วยเสมอไป|คุยต่อหรือเริ่มแชตใหม่?|บันทึกส่งต่องานที่คัดลอกได้|ตรวจด้วยผลลัพธ์เล็ก ๆ|แหล่งข้อมูลและขอบเขต', '''
ขอข้อเสนอหนึ่งหน้าแต่ได้มาห้าหน้า ให้ย้ำเงื่อนไขก่อนว่า “คงกลุ่มผู้อ่านที่ตกลงไว้ ย่อเหลือหนึ่งหน้าโดยไม่เพิ่มหัวข้อ” แล้วตรวจผลลัพธ์ถัดไป

ความยาวอาจไม่ใช่สาเหตุเดียว อาจเป็นคำสั่งขัดกัน เป้าหมายไม่ชัด ไฟล์ขาดหาย หรือโมเดลผิดพลาด ไม่มีจำนวนข้อความตายตัวที่บังคับให้ทุกคนเริ่มแชตใหม่
---
ประวัติแชตคือบันทึกที่คุณเปิดดูได้ บริบทปัจจุบันคือข้อมูลที่ส่งให้โมเดลเพื่อสร้างคำตอบครั้งนี้ ส่วนความจำที่บันทึกไว้หรือโน้ตโครงการเป็นอีกกลไกหนึ่งซึ่งขึ้นอยู่กับผลิตภัณฑ์ การมีไฟล์อยู่ไม่ได้แปลว่า AI อ่านแล้ว
---
Anthropic อธิบายว่าบริบทเป็นทรัพยากรจำกัด และกล่าวถึงการสรุป โน้ตที่เป็นระเบียบ และการดึงข้อมูลที่เกี่ยวข้อง บทสรุปอาจทำรายละเอียดตกหล่น และข้อมูลยาวอาจทำให้ใช้สาระสำคัญได้ยาก ไม่ได้แปลว่าแชตยาวทุกครั้งจะล้มเหลวหรือทุกผลิตภัณฑ์จัดการประวัติเหมือนกัน
---
คุยต่อได้หากเป้าหมายเดิมและการแก้สั้น ๆ ช่วยได้ พิจารณาแชตใหม่เมื่อเป้าหมายเปลี่ยนมากหรือข้อสรุปเก่าปนกับใหม่ซ้ำ ๆ แต่เริ่มใหม่อย่างเดียวไม่พอ ต้องให้ข้อสรุปล่าสุด ไฟล์จริงหรือลิงก์ที่เข้าถึงได้ และตัดแนวคิดที่ยกเลิกแล้ว
---
แม่แบบนี้เป็นข้อเสนอของบทความ ไม่ใช่คำสั่งเฉพาะผลิตภัณฑ์ ใส่สถานะปัจจุบัน ระบุสิ่งที่ไม่รู้ และลบข้อมูลลับ คำว่า “เสร็จแล้ว” ควรมีไฟล์หรือผลตรวจรองรับเพื่อแยกแผนออกจากงานที่ทำจริง
---
ให้ผู้ช่วยใหม่ทวนเป้าหมาย ข้อจำกัด ขั้นต่อไป และแจ้งเอกสารที่เข้าถึงไม่ได้ การสรุปน่าเชื่อถือไม่ใช่หลักฐานว่าอ่านไฟล์แล้ว ให้ตรวจเอกสารจริงและดูผลลัพธ์เล็ก ๆ ว่าตรงเงื่อนไข เช่น ความยาวหนึ่งหน้าหรือไม่
---
บทความอิสระจาก no-sleep-pika แหล่งข้อมูล Anthropic สนับสนุนคำอธิบายบริบท ส่วนตัวอย่างและแม่แบบเป็นข้อเสนอของเรา พฤติกรรมต่างกันตามผลิตภัณฑ์ ไม่ใช่การรับรองจากผู้ให้บริการ AI และ pika ไม่ได้ซ่อมความจำของโมเดล
''', '''เป้าหมาย:
ข้อสรุปล่าสุด:
เงื่อนไขที่ห้ามเปลี่ยน:
งานที่เสร็จแล้วและหลักฐาน:
งานที่เหลือ / ขั้นต่อไป:
ไฟล์หรือลิงก์ที่เข้าถึงได้:
สิ่งที่ไม่รู้ / ยังไม่ได้ตรวจ:
ก่อนเริ่ม: ทวนเป้าหมายและข้อจำกัด พร้อมแจ้งเอกสารที่เข้าถึงไม่ได้''',
'AI สองตัวแก้ไฟล์เดียวกัน? แยกโฟลเดอร์ทำงานก่อน', 'คู่มือ AI อิสระจากผู้สร้าง no-sleep-pika')

IMAGE_COPY = {
'en': ('A cartoon pika turning a pile of chat bubbles into a short checklist.', 'Keep the current decisions easy to find. Concept illustration, not an app feature.'),
'ko': ('피카가 쌓인 대화 말풍선을 짧은 체크리스트로 정리하는 카툰.', '지금 필요한 결정을 찾기 쉽게 정리하세요. 앱 기능을 묘사한 화면이 아닌 개념 삽화입니다.'),
'ja': ('積み重なった会話を短いチェックリストに整理するピカのイラスト。', '現在の決定を見つけやすく整理しましょう。アプリ機能ではなく概念のイラストです。'),
'zh-CN': ('卡通鼠兔把堆积的对话气泡整理成简短清单。', '让当前决定更容易找到。这是概念插图，不是应用功能。'),
'zh-TW': ('卡通鼠兔把堆積的對話泡泡整理成簡短清單。', '讓目前的決定更容易找到。這是概念插圖，不是應用程式功能。'),
'es': ('Una pika de dibujos convierte una pila de mensajes en una lista breve.', 'Facilita encontrar las decisiones actuales. Ilustración conceptual, no una función de la app.'),
'fr': ('Un pika dessiné transforme des bulles de conversation en une courte liste.', 'Rendez les décisions actuelles faciles à retrouver. Illustration conceptuelle, pas une fonction de l’application.'),
'de': ('Ein gezeichneter Pika ordnet viele Sprechblasen zu einer kurzen Checkliste.', 'Halte aktuelle Entscheidungen leicht auffindbar. Konzeptillustration, keine App-Funktion.'),
'pt-BR': ('Uma pika de desenho organiza várias mensagens em uma lista curta.', 'Deixe as decisões atuais fáceis de encontrar. Ilustração conceitual, não uma função do app.'),
'ru': ('Нарисованная пищуха превращает стопку сообщений в короткий список.', 'Сделайте актуальные решения заметными. Это иллюстрация идеи, а не функция приложения.'),
'id': ('Pika kartun merapikan tumpukan percakapan menjadi daftar singkat.', 'Buat keputusan terkini mudah ditemukan. Ilustrasi konsep, bukan fitur aplikasi.'),
'vi': ('Pika hoạt hình sắp xếp chồng tin nhắn thành danh sách ngắn.', 'Giúp dễ tìm các quyết định hiện tại. Đây là minh họa ý tưởng, không phải tính năng ứng dụng.'),
'hi': ('कार्टून पिका बातचीत के ढेर को छोटी सूची में बदलता हुआ।', 'मौजूदा फैसले आसानी से मिलने लायक रखें। यह विचार का चित्र है, ऐप की सुविधा नहीं।'),
'ar': ('بيكا كرتونية ترتب كومة من الرسائل في قائمة قصيرة.', 'اجعل القرارات الحالية سهلة العثور عليها. رسم توضيحي للفكرة، وليس ميزة في التطبيق.'),
'th': ('พิก้าการ์ตูนจัดกองข้อความสนทนาให้เป็นรายการสั้น ๆ', 'ทำให้ค้นหาข้อสรุปปัจจุบันได้ง่าย ภาพอธิบายแนวคิด ไม่ใช่ฟีเจอร์ของแอป'),
}
for locale, (image_alt, image_caption) in IMAGE_COPY.items():
    COPY[locale].update(image_alt=image_alt, image_caption=image_caption)

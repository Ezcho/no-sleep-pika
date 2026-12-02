"""Original completion-checking guidance; localized copy for HTML and Markdown."""
COPY = {}

def add(locale, title, intro, headings, flow, template, body):
    COPY[locale] = dict(title=title, intro=intro, headings=headings.split('|'), flow=flow.split('|'), template=template,
        paragraphs=[s.strip().split('\n\n') for s in body.strip().split('\n---\n')])

add('en', 'AI said “Done.” So why does nothing work?',
'A completion message is a report, not proof that the result works where you need it. Separate files, execution, tests, deployment and real use—and ask for evidence at each relevant step.',
'First ask: what is done?|Five different meanings of done|It worked there, but not here|Agree on the finish line first|A request you can copy|When the result still fails|Sources and scope',
'Files created|Runs locally|Checks passed|Deployed|User flow verified',
'''Please report these separately:
1. Files changed and their location
2. Where you actually ran the result
3. Checks performed and their results
4. Deployment status and public URL, if applicable
5. User flow verified in that environment
6. Anything untested, blocked or still required
Do not call untested steps complete. Do not include secrets.''', '''
Ask what “done” refers to before asking the AI to redo everything. A file may exist without having run. A local preview may work while the public website still shows the old version. The useful question is: “What did you actually verify, and where?”

This is a way to check a deliverable, not a claim that every AI tool makes the same mistake. Judge the evidence against your requested outcome.
---
Treat these as separate checkpoints: the files exist; the program runs; relevant checks pass; the intended version is deployed; the required user flow works in the target environment. Not every task needs all five. A text draft does not need deployment, while a public booking form needs more than a screenshot of local code.

Passing a test means the tested conditions passed. It does not prove every browser, account, device or future input will work. A download link, a build result and an installation check answer different questions.
---
Imagine a fictional request: “Publish a form that sends me enquiries.” The AI creates the page and opens it at localhost. The form looks right, but the public page is unchanged and no mail service has been connected. The files are prepared; the requested service is not yet verified.

A local address points to the machine serving that preview, not automatically to a public deployment. Account access, environment settings and external services may differ. State what is missing instead of treating those differences as a reason to repeat the whole task. Never paste private keys or passwords into a report.
---
Replace “make it work” with an observable outcome. For the fictional form: “On the public URL, submit a test enquiry and verify that it reaches the agreed test destination. Report any step you could not check.” Use test data and a destination you control; a check should not contact real customers or create unwanted purchases.

Agree on the required environment, the expected result and the evidence before work starts. If an external account or user approval is necessary, identify that dependency. A blocked step can be reported honestly without calling the entire result complete.
---
Copy the request below into the task. It asks for a short, inspectable report rather than a longer promise. Adapt the checkpoints to the deliverable; remove deployment for a file-only task.

An image can show appearance, but it cannot by itself prove that a button saved data or a notification arrived. Ask for the observation that matches the outcome.
---
Describe the smallest reproducible problem: which version or URL, what you did, what you expected, and what happened. Add the visible error with sensitive details removed. Ask the agent to reproduce that path and report what changed and what it checked again.

Avoid restarting from scratch or reinstalling everything as the first response. Locate the first unverified checkpoint. If the agent cannot access the target device or account, keep that limitation explicit and perform the remaining check in the appropriate environment.
---
This article is written by no-sleep-pika. The five checkpoints, fictional form example and copyable request are our editorial guidance, not an official standard or a guarantee.

Anthropic describes cases in its long-running agent experiments where code changes or limited tests were mistaken for completion, and reports that explicit end-to-end testing helped. That evidence motivates checking observable outcomes; it does not establish that every AI product always fails in the same way.
''')

add('ko', 'AI가 “완료했습니다”라고 했는데, 왜 실행이 안 될까?',
'완료 메시지만으로 내가 쓸 환경에서 동작한다는 사실까지 확인되지는 않습니다. 파일 생성·실행·테스트·배포·실사용을 나누고, 필요한 단계마다 확인한 근거를 요청해 보세요.',
'먼저, 무엇이 완료됐는지 물어보세요|완료에는 다섯 가지 단계가 있습니다|거기서는 됐는데 여기서는 안 되는 이유|시작 전에 끝나는 조건을 정하세요|그대로 붙여 넣는 확인 요청|그래도 안 된다면 이렇게 알려주세요|공식 자료와 이 글의 범위',
'파일 생성|로컬 실행|검사 통과|배포|사용 흐름 확인',
'''아래 항목을 구분해서 보고해 주세요.
1. 바꾼 파일과 저장 위치
2. 실제로 실행한 환경
3. 수행한 검사와 결과
4. 배포 여부와 공개 주소 — 해당하는 경우
5. 그 환경에서 확인한 사용자 동작
6. 확인하지 못한 부분과 남은 조건
미확인 단계를 완료라고 쓰지 말고, 비밀정보는 넣지 마세요.''', '''
처음부터 전부 다시 만들라고 하기 전에, “완료”가 어디까지를 뜻하는지 확인해 보세요. 파일은 만들어졌지만 실행하지 않았을 수도 있고, 내 컴퓨터의 미리보기만 바뀌고 공개 홈페이지는 그대로일 수도 있습니다. 필요한 질문은 “실제로 어디에서 무엇을 확인했나요?”입니다.

모든 AI 도구가 같은 실수를 한다는 뜻은 아닙니다. 내가 요청한 결과와 AI가 확인한 근거가 맞는지 살펴보자는 이야기입니다.
---
파일이 생겼는지, 프로그램이 실행되는지, 필요한 검사를 통과했는지, 원하는 버전이 배포됐는지, 실제 사용할 환경에서 필요한 동작을 확인했는지는 서로 다른 단계입니다. 모든 작업에 다섯 단계가 필요한 것은 아닙니다. 글 초안에는 배포가 필요 없지만, 공개 문의 폼은 코드 화면만으로 완료를 판단하기 어렵습니다.

테스트 통과는 검사한 조건에서 통과했다는 뜻입니다. 모든 브라우저·계정·기기·입력을 보장하지는 않습니다. 다운로드 링크 확인, 앱 빌드 성공, 설치 후 실행 확인도 각각 다른 질문에 답합니다.
---
가상의 예로 “문의가 도착하는 폼을 홈페이지에 올려줘”라고 요청했다고 해볼게요. AI가 파일을 만들고 localhost에서 열었습니다. 화면은 멀쩡하지만 공개 페이지는 그대로이고, 메일을 보내는 서비스도 연결되지 않았습니다. 파일 준비는 끝났지만 요청한 서비스의 동작은 아직 확인되지 않은 상태입니다.

로컬 주소는 미리보기를 제공하는 컴퓨터를 가리키며, 자동으로 공개 주소가 되지는 않습니다. 계정 권한·환경 설정·외부 서비스도 다를 수 있습니다. 무엇이 빠졌는지 나눠 적어야 불필요한 재작업을 줄일 수 있습니다. 보고서에 비밀키나 비밀번호를 붙여 넣지는 마세요.
---
“잘되게 만들어줘” 대신 눈으로 확인할 결과를 정해 보세요. 앞의 예라면 “공개 주소에서 테스트 문의를 보내고, 정한 테스트 수신처에 도착하는지 확인해줘. 확인하지 못한 단계는 따로 적어줘”입니다. 테스트용 정보와 관리하는 수신처를 쓰고, 실제 고객에게 연락하거나 원치 않는 결제가 발생하는 검사는 피하세요.

필요한 환경, 기대하는 결과, 확인할 근거를 먼저 정하면 완료의 의미가 선명해집니다. 외부 계정이나 사용자 승인이 필요하다면 그 조건도 밝혀야 합니다. 막힌 단계를 솔직히 보고하는 것과 모든 작업을 완료했다고 쓰는 것은 다릅니다.
---
아래 요청을 작업 지시에 붙여 넣어 보세요. 긴 다짐보다 짧고 확인 가능한 결과 보고를 받기 위한 양식입니다. 파일만 전달받는 작업이라면 배포 항목은 빼도 됩니다.

스크린샷은 모양을 보여줄 수 있지만, 버튼을 눌러 데이터가 저장됐거나 알림이 도착했다는 확인까지 대신하지는 못합니다. 원하는 결과에 맞는 확인 내용을 요청하세요.
---
어느 버전이나 주소에서, 무엇을 눌렀고, 무엇을 기대했으며, 실제로는 어떻게 됐는지 적어 주세요. 오류 문구는 민감한 내용을 지운 뒤 함께 전달하면 좋습니다. AI에게 그 순서를 재현하고, 바꾼 내용과 다시 확인한 결과를 보고하게 하세요.

처음부터 전체를 재설치하거나 새로 만드는 것보다, 확인이 끊긴 첫 단계를 찾는 편이 도움이 됩니다. AI가 실제 기기나 계정에 접근할 수 없다면 그 한계를 남기고, 해당 환경에서 마지막 확인을 진행하세요.
---
이 글은 no-sleep-pika가 작성했습니다. 다섯 단계, 가상의 문의 폼 사례, 확인 요청 양식은 이해를 돕기 위한 자체 제안이며 공식 표준이나 성공 보장이 아닙니다.

Anthropic은 장시간 에이전트 실험에서 코드 수정이나 제한된 테스트만으로 완료를 판단하는 사례를 설명하고, 전체 사용 흐름을 검증하도록 명시했을 때 도움이 됐다고 보고했습니다. 이 글은 그 문제의식을 참고하되, 모든 AI 제품이 항상 같은 오류를 낸다고 일반화하지 않습니다.
''')

add('ja', 'AIは「完了」と言ったのに、なぜ動かない？',
'完了報告だけでは、使いたい環境で動く証拠にはなりません。ファイル、実行、テスト、公開、実際の操作を分けて確認しましょう。',
'何が完了したのかを聞く|完了を五つに分ける|環境が変われば結果も変わる|先に完了条件を決める|コピーして使える確認依頼|まだ動かないときは|資料と対象範囲',
'ファイル作成|ローカル実行|テスト通過|公開|操作確認',
'''次を分けて報告してください。
1. 変更したファイルと保存先
2. 実際に実行した環境
3. 行った確認と結果
4. 公開状況とURL（該当する場合）
5. その環境で確認した利用者の操作
6. 未確認の点と残っている条件
未確認を完了とせず、秘密情報は含めないでください。''', '''
全部を作り直す前に、「完了」がどこまでを指すか聞きましょう。ファイルを作っただけかもしれませんし、手元のプレビューだけが更新されたのかもしれません。「どこで何を確認したか」が大切です。すべてのAIが同じ誤りをするという話ではありません。
---
ファイル作成、実行、必要なテスト、対象版の公開、実際の利用環境での操作確認は別の段階です。文章の下書きに公開作業は不要ですが、問い合わせフォームにはコードの画像以上の確認が必要です。

テスト通過は検査した条件での結果です。すべてのブラウザ、端末、アカウントを保証しません。
---
架空の例です。「問い合わせが届くフォームを公開して」と頼んだところ、localhostで見た目だけ動きました。公開ページは古いままでメールサービスも未接続なら、ファイルはできても依頼の結果は未確認です。

ローカルのアドレスは自動的に公開URLにはなりません。設定や権限の違いを記録し、報告に秘密鍵やパスワードを貼らないでください。
---
「動くように」ではなく、「公開URLからテストを送り、指定したテスト受信先で届くことを確認」と頼みます。管理できる宛先とテスト用データを使い、実際の顧客への連絡や不要な購入は避けます。

必要な環境、期待する結果、確認方法を先に決めましょう。権限や承認が必要なら未完了の条件として伝えます。
---
下の依頼を作業指示に添えてください。ファイル納品だけなら公開の項目は外せます。

画面の画像だけでは、保存や通知の到着までは証明できません。期待する動作に合う確認を求めましょう。
---
版やURL、行った操作、期待した結果、実際の結果を伝えます。エラーは秘密情報を除いて添え、その手順の再現と修正後の再確認を依頼しましょう。

すべてを再インストールする前に、最初の未確認段階を探します。対象端末やアカウントにアクセスできない場合は、その限界を明記します。
---
no-sleep-pikaによる記事です。五段階、架空のフォーム例、依頼文は編集上の提案であり、公式規格や成功保証ではありません。

Anthropicは長時間エージェントの実験で、限定的なテストだけで完了と判断する例と、利用の一連の流れを明示的に検証する効果を報告しています。すべてのAI製品への一般化はしていません。
''')

add('zh-CN', 'AI 说“完成了”，为什么还是运行不了？',
'完成报告不等于目标环境中的运行证据。把文件、运行、测试、部署和实际操作分开检查。',
'先问清楚完成了什么|完成有五个层次|这里能用，那里不能用|先约定完成条件|可直接复制的检查请求|仍然失败时怎么反馈|资料与范围',
'文件生成|本地运行|检查通过|部署|操作验证',
'''请分别报告：
1. 修改的文件及保存位置
2. 实际运行的环境
3. 做过的检查和结果
4. 部署状态及公开网址（如适用）
5. 在该环境中验证的用户操作
6. 未验证之处和剩余条件
不要把未验证写成已完成，不要包含密钥等秘密信息。''', '''
先别急着全部重做，问清“完成”到哪一步。文件可能已生成却没运行，本地预览可能更新而公开网站没有。关键问题是：“实际在哪里验证了什么？”这不是说所有AI都会犯同一种错误，而是让证据对应需求。
---
文件存在、程序运行、相关检查通过、目标版本部署、实际环境中的用户操作验证，是不同层次。文字草稿不需要部署，但公开表单不能只凭代码截图验收。

测试通过只说明已测试的条件通过，不能保证所有浏览器、设备、账号或输入都可用。
---
假设你要发布一个能收到咨询的表单。AI在localhost打开了页面，但公开页面仍旧，邮件服务也没连接。此时文件准备好了，需求结果却还没验证。

本地地址不会自动变成公开地址。账号权限、设置和外部服务可能不同。列出缺失条件，不要把私钥或密码贴进报告。
---
把“弄好它”改成可观察的结果：“从公开网址发送测试咨询，并确认指定测试收件方收到；未验证的步骤另列。”使用测试数据和自己管理的收件方，避免联系真实客户或产生意外购买。

先明确环境、结果和证据。需要外部账号或用户批准，就说明依赖，不要把受阻步骤算作完成。
---
把下面的请求附在任务后面。只交付文件时，可以删掉部署项。

截图能证明外观，却不能单独证明数据已保存或通知已到达。检查内容要匹配目标。
---
反馈版本或网址、操作步骤、预期与实际结果，并附上去除敏感内容的错误信息。要求重现该路径，说明修改及重新验证的结果。

不要一开始就全部重装。先找第一个尚未验证的阶段；无法访问真实设备或账号时，明确说明并在相应环境补验。
---
本文由no-sleep-pika撰写。五阶段、虚构表单案例和请求模板是编辑建议，不是官方标准或成功保证。

Anthropic在长时间运行代理的实验中描述了有限测试后过早宣布完成的情况，以及明确要求端到端验证带来的帮助。这不能推断所有AI产品都会同样失败。
''')

add('zh-TW', 'AI 說「完成了」，為什麼還是跑不起來？',
'完成報告不等於目標環境中的執行證據。把檔案、執行、測試、部署和實際操作分開確認。',
'先問完成了什麼|完成有五個層次|這裡能用，那裡不能用|先約定完成條件|可直接複製的確認要求|仍然失敗時如何回報|資料與範圍',
'建立檔案|本機執行|檢查通過|部署|操作驗證',
'''請分別回報：
1. 修改的檔案及位置
2. 實際執行的環境
3. 做過的檢查與結果
4. 部署狀態與公開網址（如適用）
5. 在該環境驗證的使用者操作
6. 未確認之處與剩餘條件
不要把未驗證寫成完成，也不要包含機密資訊。''', '''
先別全部重做，問清楚「完成」到哪一步。檔案可能建立了卻沒執行，本機預覽可能更新而公開網站沒有。重點是「實際在哪裡確認了什麼」。這不是說每個AI都會犯一樣的錯，而是讓證據對得上需求。
---
檔案存在、程式執行、相關檢查通過、目標版本部署、實際環境的操作驗證，是不同層次。文字草稿不需要部署，但公開表單不能只靠程式碼截圖驗收。

測試通過只代表測過的條件通過，不保證所有瀏覽器、裝置、帳號或輸入都適用。
---
假設你想發布能收到詢問的表單。AI在localhost開啟頁面，但公開頁面仍是舊版，寄信服務也未連接。檔案準備好了，需求結果卻還沒驗證。

本機網址不會自動成為公開網址。權限、設定、外部服務可能不同。列出缺少的條件，不要將私密金鑰或密碼貼進報告。
---
把「弄到能用」改成可觀察的結果：「從公開網址送出測試詢問，確認指定測試收件方收到；未確認步驟另列。」使用測試資料與自己管理的收件方，避免聯絡真實客戶或產生意外購買。

先約定環境、結果與證據。需要帳號或使用者核准，就說明依賴條件，不能把受阻的步驟算成完成。
---
將下方要求附在任務後面。只交付檔案時可刪掉部署項目。

截圖能顯示外觀，但無法單獨證明資料已儲存或通知已送達。確認方式要配合目標。
---
回報版本或網址、操作步驟、預期與實際結果，並附上刪除敏感資訊的錯誤訊息。要求重現該流程，回報修正與重新檢查的結果。

先找出第一個未驗證階段，不必立刻全部重裝。無法存取目標裝置或帳號時，保留限制說明並在適當環境補驗。
---
本文由no-sleep-pika撰寫。五階段、虛構表單範例與要求模板是編輯建議，不是官方標準或成功保證。

Anthropic在長時間代理實驗中描述了有限測試後過早宣告完成的情況，以及明確要求端到端驗證帶來的幫助。這不代表所有AI產品都會同樣失敗。
''')

add('es', 'La IA dijo «Terminado». ¿Por qué no funciona?',
'Un mensaje de finalización no demuestra que el resultado funcione en tu entorno. Separa archivos, ejecución, pruebas, publicación y uso real.',
'¿Qué está terminado?|Cinco comprobaciones distintas|Aquí funciona, allí no|Define el resultado antes|Una petición para copiar|Si sigue fallando|Fuentes y alcance',
'Archivos|Ejecución local|Pruebas|Publicación|Uso verificado',
'''Informa por separado:
1. Archivos modificados y ubicación
2. Entorno donde lo ejecutaste
3. Comprobaciones y resultados
4. Publicación y URL pública, si corresponde
5. Recorrido del usuario verificado allí
6. Lo no comprobado y las condiciones pendientes
No des por terminado lo no verificado. No incluyas secretos.''', '''
Antes de rehacerlo todo, pregunta qué significa «terminado». Puede haber archivos sin ejecutar o una vista local actualizada mientras la web pública sigue igual. Pregunta dónde se verificó cada resultado. No todas las herramientas de IA cometen el mismo error.
---
Distingue crear archivos, ejecutar, superar pruebas pertinentes, publicar la versión correcta y comprobar el uso en el entorno de destino. Un borrador no necesita publicación; un formulario público necesita más que una captura del código.

Una prueba superada cubre sus condiciones, no todos los dispositivos, cuentas o entradas posibles.
---
Ejemplo ficticio: pides publicar un formulario de consultas. La IA lo abre en localhost, pero la web pública no cambia y falta conectar el correo. Los archivos están preparados; el servicio solicitado aún no está verificado.

Una dirección local no es automáticamente pública. Permisos, configuración y servicios externos pueden diferir. Identifica lo pendiente sin compartir contraseñas ni claves privadas.
---
Define un resultado observable: «Envía una consulta de prueba desde la URL pública y confirma su llegada al destinatario de prueba acordado». Usa datos de prueba y destinos que controles, sin contactar clientes reales ni efectuar compras involuntarias.

Aclara entorno, resultado y evidencia. Si falta acceso o aprobación, informa del bloqueo en lugar de declarar todo terminado.
---
Copia la petición siguiente y elimina los pasos que no correspondan. Una entrega de archivos no necesita publicación.

Una captura muestra la apariencia, pero no prueba por sí sola que se guardaran datos o llegara una notificación.
---
Indica versión o URL, pasos, resultado esperado y resultado observado. Adjunta el error sin información sensible. Pide reproducir ese recorrido y explicar la corrección y las nuevas comprobaciones.

Busca el primer paso no verificado antes de reinstalar todo. Si la IA no accede a la cuenta o dispositivo real, declara esa limitación y comprueba allí lo pendiente.
---
Artículo de no-sleep-pika. Los cinco pasos, el ejemplo ficticio y la plantilla son propuestas editoriales, no normas oficiales ni garantías.

Anthropic documentó en sus experimentos agentes que daban por terminado el trabajo tras pruebas limitadas, y la utilidad de pedir comprobaciones de extremo a extremo. No demuestra que todos los productos de IA fallen igual.
''')

add('fr', 'L’IA dit « Terminé ». Alors pourquoi rien ne fonctionne ?',
'Un compte rendu ne prouve pas que le résultat fonctionne dans votre environnement. Distinguez fichiers, exécution, tests, mise en ligne et usage réel.',
'Qu’est-ce qui est terminé ?|Cinq vérifications différentes|Cela marche ici, mais pas là|Définir le résultat attendu|Une demande à copier|Si le problème persiste|Sources et portée',
'Fichiers créés|Exécution locale|Tests réussis|Mise en ligne|Usage vérifié',
'''Présentez séparément :
1. Les fichiers modifiés et leur emplacement
2. L’environnement d’exécution réel
3. Les vérifications et leurs résultats
4. La mise en ligne et son URL, si applicable
5. Le parcours utilisateur vérifié sur cet environnement
6. Les éléments non vérifiés et les conditions restantes
Ne déclarez pas terminée une étape non vérifiée. Aucun secret dans le rapport.''', '''
Avant de tout refaire, demandez ce que « terminé » couvre. Un fichier peut exister sans avoir été exécuté. L’aperçu local peut être à jour alors que le site public ne l’est pas. Demandez où et comment le résultat a été vérifié. Il ne s’agit pas d’attribuer la même erreur à toutes les IA.
---
Séparez création des fichiers, exécution, tests pertinents, publication de la bonne version et vérification du parcours dans l’environnement cible. Un brouillon ne nécessite pas de publication ; un formulaire public exige plus qu’une capture du code.

Un test réussi couvre les conditions testées, pas tous les appareils, comptes ou cas possibles.
---
Exemple fictif : vous demandez un formulaire qui vous transmet les demandes. L’IA l’ouvre sur localhost, mais le site public n’a pas changé et le service de courrier reste déconnecté. Les fichiers sont prêts ; le service demandé n’est pas vérifié.

Une adresse locale n’est pas automatiquement publique. Les autorisations, réglages et services externes peuvent différer. Listez les manques sans divulguer mots de passe ou clés privées.
---
Précisez un résultat observable : « Envoyez une demande de test depuis l’URL publique et vérifiez sa réception à la destination de test convenue. » Utilisez des données et destinataires de test maîtrisés, sans contacter de vrais clients ni déclencher d’achat involontaire.

Convenez de l’environnement et des preuves. Une autorisation manquante doit rester une condition à remplir, pas une étape déclarée terminée.
---
Adaptez la demande ci-dessous au livrable. Supprimez la publication si vous attendez seulement un fichier.

Une capture montre l’apparence, mais ne prouve pas à elle seule l’enregistrement de données ou l’arrivée d’une notification.
---
Indiquez version ou URL, manipulations, résultat attendu et résultat obtenu. Retirez les informations sensibles du message d’erreur. Demandez de reproduire ce parcours puis de rapporter la correction et les nouvelles vérifications.

Cherchez d’abord la première étape non vérifiée. Si l’IA n’accède pas au compte ou à l’appareil cible, gardez cette limite explicite et vérifiez dans le bon environnement.
---
Article de no-sleep-pika. Les cinq étapes, l’exemple fictif et le modèle sont nos conseils éditoriaux, pas une norme officielle ni une garantie.

Anthropic décrit dans ses expériences des déclarations de fin après des tests limités, et l’intérêt de demander une validation de bout en bout. Cela ne signifie pas que tous les produits d’IA échouent ainsi.
''')

add('de', 'Die KI sagt „Fertig“. Warum funktioniert es trotzdem nicht?',
'Eine Fertigmeldung belegt noch nicht, dass das Ergebnis in deiner Umgebung läuft. Trenne Dateien, Ausführung, Tests, Veröffentlichung und tatsächliche Nutzung.',
'Was genau ist fertig?|Fünf getrennte Prüfschritte|Hier funktioniert es, dort nicht|Das Ziel vorher festlegen|Eine Anfrage zum Kopieren|Wenn es weiter scheitert|Quellen und Geltungsbereich',
'Dateien erstellt|Lokal gestartet|Tests bestanden|Veröffentlicht|Nutzung geprüft',
'''Bitte getrennt berichten:
1. Geänderte Dateien und Speicherort
2. Tatsächliche Ausführungsumgebung
3. Durchgeführte Prüfungen und Ergebnisse
4. Veröffentlichung und öffentliche URL, falls relevant
5. Dort geprüfter Nutzerablauf
6. Ungeprüftes und noch fehlende Voraussetzungen
Ungeprüfte Schritte nicht als fertig melden. Keine Geheimnisse angeben.''', '''
Frage vor einem kompletten Neustart, was „fertig“ bedeutet. Dateien können existieren, ohne gestartet worden zu sein. Die lokale Vorschau kann aktuell sein, die öffentliche Website aber nicht. Entscheidend ist, was wo geprüft wurde. Nicht jede KI macht denselben Fehler.
---
Unterscheide Dateierstellung, Ausführung, relevante Tests, Veröffentlichung der richtigen Version und Prüfung des Nutzerablaufs im Zielsystem. Ein Textentwurf braucht keine Bereitstellung; ein öffentliches Formular mehr als ein Codebild.

Bestandene Tests bestätigen die geprüften Bedingungen, nicht alle Geräte, Konten oder Eingaben.
---
Ein fiktives Beispiel: Ein Kontaktformular soll Nachrichten zustellen. Die KI zeigt es unter localhost, aber die öffentliche Seite ist unverändert und der Maildienst nicht verbunden. Die Dateien sind vorbereitet; das gewünschte Ergebnis ist ungeprüft.

Eine lokale Adresse ist nicht automatisch öffentlich. Rechte, Einstellungen und externe Dienste können abweichen. Fehlendes benennen, ohne Passwörter oder private Schlüssel weiterzugeben.
---
Vereinbare ein beobachtbares Ergebnis: „Sende über die öffentliche URL eine Testanfrage und bestätige ihren Eingang beim vereinbarten Testempfänger.“ Nutze Testdaten und kontrollierte Empfänger, ohne echte Kunden anzuschreiben oder unbeabsichtigte Käufe auszulösen.

Umgebung, Ergebnis und Nachweis gehören zum Auftrag. Fehlender Zugriff oder nötige Zustimmung sind offene Bedingungen.
---
Passe die folgende Anfrage an. Bei einer reinen Dateiabgabe entfällt die Veröffentlichung.

Ein Bildschirmfoto zeigt das Aussehen, beweist aber allein weder gespeicherte Daten noch zugestellte Benachrichtigungen.
---
Nenne Version oder URL, Schritte, erwartetes und tatsächliches Ergebnis. Entferne sensible Angaben aus Fehlermeldungen. Bitte um Reproduktion des Ablaufs sowie Bericht über Änderung und erneute Prüfung.

Suche zunächst den ersten ungeprüften Schritt statt alles neu zu installieren. Ohne Zugriff auf Zielgerät oder Konto muss die verbleibende Prüfung dort erfolgen.
---
Dieser Artikel stammt von no-sleep-pika. Die fünf Schritte, das fiktive Beispiel und die Vorlage sind redaktionelle Vorschläge, kein offizieller Standard und keine Garantie.

Anthropic beschreibt aus Agentenexperimenten verfrühte Fertigmeldungen nach begrenzten Tests und den Nutzen ausdrücklich verlangter Ende-zu-Ende-Prüfungen. Das lässt sich nicht pauschal auf alle KI-Produkte übertragen.
''')

add('pt-BR', 'A IA disse “Pronto”. Por que ainda não funciona?',
'Uma mensagem de conclusão não prova que o resultado funciona no seu ambiente. Separe arquivos, execução, testes, publicação e uso real.',
'O que está pronto?|Cinco verificações diferentes|Funciona lá, mas não aqui|Combine o resultado antes|Um pedido para copiar|Se ainda falhar|Fontes e escopo',
'Arquivos criados|Execução local|Testes aprovados|Publicado|Uso verificado',
'''Informe separadamente:
1. Arquivos alterados e localização
2. Ambiente onde executou de fato
3. Verificações e resultados
4. Publicação e URL pública, se aplicável
5. Fluxo do usuário verificado nesse ambiente
6. Pontos não verificados e condições pendentes
Não marque etapas não verificadas como concluídas. Não inclua segredos.''', '''
Antes de refazer tudo, pergunte o que “pronto” significa. Arquivos podem existir sem terem sido executados. A prévia local pode mudar enquanto o site público continua antigo. Pergunte o que foi verificado e onde. Isso não significa que toda IA cometa o mesmo erro.
---
Criar arquivos, executar, passar nos testes relevantes, publicar a versão pretendida e verificar o uso no destino são etapas distintas. Um rascunho não precisa de publicação; um formulário público exige mais que uma captura do código.

Testes aprovados cobrem as condições testadas, não todos os dispositivos, contas ou entradas.
---
Exemplo fictício: você pede um formulário que entregue mensagens. A IA abre a página em localhost, mas o site público não mudou e o serviço de e-mail não foi conectado. Os arquivos estão preparados; o resultado solicitado ainda não foi verificado.

Um endereço local não se torna público automaticamente. Permissões, configurações e serviços podem diferir. Identifique o que falta sem compartilhar senhas ou chaves privadas.
---
Defina um resultado observável: “Envie uma consulta de teste pela URL pública e confirme a chegada ao destinatário de teste combinado.” Use dados e destinos controlados, sem contatar clientes reais ou gerar compras indesejadas.

Combine ambiente, resultado e evidência. Acesso ou aprovação pendentes devem ser informados como condições ainda necessárias.
---
Adapte o pedido abaixo. Para entrega apenas de arquivos, retire o item de publicação.

Uma imagem mostra aparência, mas não comprova sozinha que dados foram salvos ou uma notificação chegou.
---
Informe versão ou URL, ações, resultado esperado e observado. Remova dados sensíveis do erro. Peça para reproduzir esse caminho e relatar a mudança e as novas verificações.

Procure o primeiro ponto não verificado antes de reinstalar tudo. Sem acesso ao dispositivo ou conta de destino, mantenha a limitação explícita e confira o restante no ambiente correto.
---
Artigo da no-sleep-pika. As etapas, o exemplo fictício e o modelo são sugestões editoriais, não um padrão oficial nem garantia.

A Anthropic descreveu experimentos com agentes que anunciavam conclusão após testes limitados e a ajuda de exigir testes de ponta a ponta. Isso não prova que todos os produtos de IA falhem da mesma maneira.
''')

add('ru', 'ИИ сказал «Готово». Почему же ничего не работает?',
'Сообщение о завершении ещё не доказывает работу в вашей среде. Разделяйте файлы, запуск, проверки, публикацию и реальный пользовательский сценарий.',
'Что именно готово?|Пять разных проверок|Здесь работает, там — нет|Сначала определите результат|Запрос, который можно скопировать|Если ошибка осталась|Источники и рамки статьи',
'Файлы созданы|Локальный запуск|Проверки пройдены|Опубликовано|Сценарий проверен',
'''Сообщите отдельно:
1. Изменённые файлы и их расположение
2. Где результат действительно запускался
3. Выполненные проверки и результаты
4. Статус публикации и публичный URL, если применимо
5. Проверенный там пользовательский сценарий
6. Непроверенные части и оставшиеся условия
Не называйте непроверенное завершённым. Не включайте секреты.''', '''
Прежде чем всё переделывать, уточните смысл слова «готово». Файлы могли быть созданы, но не запущены; локальный просмотр обновлён, а публичный сайт — нет. Спросите, что и где действительно проверялось. Это не утверждение об одинаковых ошибках всех ИИ.
---
Создание файлов, запуск, нужные тесты, публикация целевой версии и проверка пользовательского сценария — разные этапы. Черновику текста публикация не нужна, а публичной форме недостаточно снимка кода.

Пройденный тест подтверждает проверенные условия, а не все устройства, аккаунты и входные данные.
---
Вымышленный пример: вы просите опубликовать форму для получения обращений. ИИ открывает localhost, но публичная страница старая, а почтовый сервис не подключён. Файлы готовы, но требуемый результат не проверен.

Локальный адрес не становится публичным автоматически. Права, настройки и внешние сервисы могут различаться. Перечислите недостающее, не передавая пароли и закрытые ключи.
---
Задайте наблюдаемый результат: «Отправьте тестовое обращение с публичного URL и проверьте получение согласованным тестовым адресатом». Используйте тестовые данные и свои адреса, не связывайтесь с реальными клиентами и не совершайте нежелательных покупок.

Заранее определите среду, результат и доказательство. Отсутствующий доступ или согласование — оставшееся условие, а не выполненный шаг.
---
Адаптируйте запрос ниже. Если нужен только файл, уберите публикацию.

Снимок экрана показывает внешний вид, но сам по себе не доказывает сохранение данных или доставку уведомления.
---
Сообщите версию или URL, действия, ожидаемый и фактический результат. Удалите секреты из текста ошибки. Попросите воспроизвести сценарий и описать исправление с повторной проверкой.

Сначала найдите первый непроверенный этап, а не переустанавливайте всё. Если ИИ не имеет доступа к нужному устройству или аккаунту, зафиксируйте ограничение и проверьте там.
---
Статья no-sleep-pika. Пять этапов, вымышленный пример и шаблон — редакционные рекомендации, не официальный стандарт и не гарантия.

Anthropic описала в экспериментах преждевременные заявления о завершении после ограниченных тестов и пользу явного требования сквозной проверки. Это не доказательство одинакового поведения всех продуктов ИИ.
''')

add('id', 'AI bilang “Selesai”. Mengapa tetap tidak berjalan?',
'Laporan selesai bukan bukti hasil bekerja di lingkungan Anda. Pisahkan berkas, menjalankan, pengujian, publikasi, dan penggunaan nyata.',
'Apa yang sudah selesai?|Lima pemeriksaan berbeda|Berjalan di sana, gagal di sini|Sepakati hasil sejak awal|Permintaan siap salin|Jika masih gagal|Sumber dan cakupan',
'Berkas dibuat|Jalan lokal|Uji lolos|Dipublikasikan|Alur diverifikasi',
'''Laporkan secara terpisah:
1. Berkas yang diubah dan lokasinya
2. Lingkungan tempat hasil benar-benar dijalankan
3. Pemeriksaan dan hasilnya
4. Status publikasi dan URL publik jika relevan
5. Alur pengguna yang diverifikasi di sana
6. Hal yang belum diuji dan syarat yang tersisa
Jangan menyebut langkah belum diuji sebagai selesai. Jangan sertakan rahasia.''', '''
Sebelum mengulang semuanya, tanyakan arti “selesai”. Berkas bisa sudah dibuat tetapi belum dijalankan. Pratinjau lokal mungkin berubah sementara situs publik masih lama. Tanyakan apa yang benar-benar diperiksa dan di mana. Tidak semua AI melakukan kesalahan yang sama.
---
Pembuatan berkas, eksekusi, pengujian relevan, publikasi versi yang dituju, dan verifikasi alur pengguna adalah tahap berbeda. Draf tulisan tidak memerlukan publikasi; formulir publik membutuhkan lebih dari tangkapan layar kode.

Uji yang lolos hanya membuktikan kondisi yang diuji, bukan semua perangkat, akun, atau masukan.
---
Contoh fiktif: Anda meminta formulir pengiriman pertanyaan. AI membukanya di localhost, tetapi situs publik belum berubah dan layanan email belum terhubung. Berkas siap, hasil yang diminta belum diverifikasi.

Alamat lokal tidak otomatis menjadi alamat publik. Izin, pengaturan, dan layanan luar dapat berbeda. Sebutkan yang kurang tanpa menempelkan kata sandi atau kunci pribadi.
---
Tetapkan hasil yang terlihat: “Kirim pertanyaan uji dari URL publik dan pastikan sampai ke penerima uji yang disepakati.” Gunakan data dan tujuan yang Anda kelola, tanpa menghubungi pelanggan sungguhan atau membuat pembelian tak diinginkan.

Sepakati lingkungan, hasil, dan bukti. Akses atau persetujuan yang belum tersedia harus dinyatakan sebagai syarat tersisa.
---
Sesuaikan permintaan di bawah. Hapus publikasi bila hanya membutuhkan berkas.

Gambar menunjukkan tampilan, tetapi tidak sendirian membuktikan penyimpanan data atau penerimaan notifikasi.
---
Sebutkan versi atau URL, langkah, hasil yang diharapkan, dan hasil sebenarnya. Hapus data sensitif dari pesan kesalahan. Minta agen mengulang alur itu serta melaporkan perbaikan dan pemeriksaan ulang.

Cari tahap pertama yang belum diperiksa sebelum memasang ulang semuanya. Jika akun atau perangkat tujuan tidak dapat diakses AI, nyatakan batasnya dan lakukan pemeriksaan di lingkungan yang tepat.
---
Artikel oleh no-sleep-pika. Lima tahap, contoh fiktif, dan templat merupakan saran editorial, bukan standar resmi atau jaminan.

Anthropic menjelaskan eksperimen agen yang terlalu cepat menganggap tugas selesai setelah pengujian terbatas serta manfaat meminta pengujian menyeluruh. Ini tidak berarti semua produk AI gagal dengan cara sama.
''')

add('hi', 'AI ने कहा “पूरा हो गया।” फिर भी काम क्यों नहीं करता?',
'पूरा होने का संदेश इस बात का प्रमाण नहीं है कि परिणाम आपके वातावरण में चलता है। फ़ाइल, चलाना, जाँच, प्रकाशन और वास्तविक उपयोग अलग-अलग देखें।',
'आखिर पूरा क्या हुआ?|पाँच अलग जाँचें|वहाँ चलता है, यहाँ नहीं|पहले तय करें पूरा होने की शर्त|कॉपी करने योग्य अनुरोध|फिर भी समस्या हो तो|स्रोत और दायरा',
'फ़ाइल बनी|स्थानीय रूप से चला|जाँच सफल|प्रकाशित|उपयोग सत्यापित',
'''कृपया अलग-अलग बताएँ:
1. बदली गई फ़ाइलें और उनका स्थान
2. वास्तव में चलाने का वातावरण
3. की गई जाँचें और परिणाम
4. प्रकाशन की स्थिति और सार्वजनिक URL, यदि लागू हो
5. उस वातावरण में सत्यापित उपयोगकर्ता क्रिया
6. बिना जाँचे हिस्से और बाकी शर्तें
बिना जाँचे चरण को पूरा न कहें। गोपनीय जानकारी न दें।''', '''
सब कुछ दोबारा बनवाने से पहले पूछें कि “पूरा” किस चरण तक है। फ़ाइल बन गई हो, लेकिन चली न हो। स्थानीय पूर्वावलोकन बदल गया हो, पर सार्वजनिक वेबसाइट नहीं। पूछें कि वास्तव में कहाँ क्या जाँचा गया। इसका अर्थ यह नहीं कि हर AI एक जैसी गलती करता है।
---
फ़ाइल बनना, प्रोग्राम चलना, संबंधित जाँचों का सफल होना, सही संस्करण का प्रकाशन और लक्ष्य वातावरण में उपयोगकर्ता की क्रिया का सत्यापन अलग चरण हैं। लेख के मसौदे को प्रकाशन जरूरी नहीं, पर सार्वजनिक फ़ॉर्म को कोड की तस्वीर से अधिक प्रमाण चाहिए।

सफल परीक्षण केवल जाँची गई परिस्थितियों को बताता है, हर डिवाइस, खाते या इनपुट को नहीं।
---
एक काल्पनिक उदाहरण: आपने संपर्क संदेश पाने वाला फ़ॉर्म प्रकाशित करने को कहा। AI ने localhost पर पेज खोल दिया, पर सार्वजनिक पेज पुराना है और ईमेल सेवा जुड़ी नहीं। फ़ाइलें तैयार हैं, माँगा गया परिणाम अभी सत्यापित नहीं है।

स्थानीय पता अपने-आप सार्वजनिक नहीं बनता। अनुमतियाँ, सेटिंग और बाहरी सेवाएँ अलग हो सकती हैं। कमी बताएँ, लेकिन पासवर्ड या निजी कुंजी रिपोर्ट में न डालें।
---
देख सकने योग्य परिणाम तय करें: “सार्वजनिक URL से परीक्षण संदेश भेजें और तय किए गए परीक्षण प्राप्तकर्ता तक पहुँचने की पुष्टि करें।” परीक्षण डेटा और अपने नियंत्रण वाले पते उपयोग करें; असली ग्राहकों को संदेश या अनचाही खरीद न हो।

वातावरण, परिणाम और प्रमाण पहले तय करें। खाते तक पहुँच या अनुमति बाकी हो तो उसे बाकी शर्त बताएँ।
---
नीचे का अनुरोध अपने काम के अनुसार बदलें। केवल फ़ाइल चाहिए तो प्रकाशन वाला बिंदु हटा दें।

स्क्रीनशॉट रूप दिखा सकता है, लेकिन अकेला यह साबित नहीं करता कि डेटा सेव हुआ या सूचना पहुँची।
---
संस्करण या URL, किए गए कदम, अपेक्षित और वास्तविक परिणाम बताएँ। त्रुटि संदेश से संवेदनशील जानकारी हटा दें। उसी क्रम को दोहराने और सुधार के बाद फिर जाँचने को कहें।

सब कुछ फिर से स्थापित करने से पहले पहला बिना जाँचा चरण खोजें। AI को लक्ष्य खाते या डिवाइस की पहुँच न हो तो सीमा स्पष्ट रखें और सही वातावरण में बाकी जाँच करें।
---
लेख no-sleep-pika का है। पाँच चरण, काल्पनिक उदाहरण और अनुरोध हमारे संपादकीय सुझाव हैं, आधिकारिक मानक या गारंटी नहीं।

Anthropic ने लंबे एजेंट प्रयोगों में सीमित परीक्षण के बाद जल्द पूरा घोषित करने के उदाहरण और पूरे उपयोग क्रम की स्पष्ट जाँच का लाभ बताया। इसे सभी AI उत्पादों पर लागू नहीं माना जा सकता।
''')

add('ar', 'قال الذكاء الاصطناعي «تمّ». فلماذا لا يعمل؟',
'رسالة الإنجاز ليست دليلاً على أن النتيجة تعمل في بيئتك. افصل بين الملفات والتشغيل والاختبار والنشر والاستخدام الفعلي.',
'ما الذي اكتمل فعلاً؟|خمس نقاط تحقق مختلفة|يعمل هناك ولا يعمل هنا|حدّد النتيجة مسبقاً|طلب يمكنك نسخه|إذا استمر الخلل|المصادر ونطاق المقال',
'إنشاء الملفات|تشغيل محلي|اجتياز الفحوص|النشر|التحقق من الاستخدام',
'''يرجى توضيح كل بند على حدة:
1. الملفات المعدّلة ومكانها
2. البيئة التي شُغّلت فيها النتيجة فعلياً
3. الفحوص المنفذة ونتائجها
4. حالة النشر والرابط العام إن كان ذلك مطلوباً
5. خطوات المستخدم التي تحققت منها في تلك البيئة
6. الأجزاء غير المفحوصة والشروط المتبقية
لا تصف خطوة غير مفحوصة بأنها مكتملة، ولا تدرج أسراراً.''', '''
قبل طلب إعادة العمل كله، اسأل عن معنى «تمّ». ربما أُنشئت الملفات دون تشغيلها، أو تغيّرت المعاينة المحلية وبقي الموقع العام كما هو. السؤال المفيد هو: ما الذي فُحص فعلاً وأين؟ ليس المقصود أن كل أدوات الذكاء الاصطناعي ترتكب الخطأ نفسه.
---
إنشاء الملفات، والتشغيل، واجتياز الفحوص المناسبة، ونشر النسخة المطلوبة، والتحقق من خطوات المستخدم في البيئة المستهدفة أمور مختلفة. مسودة النص لا تحتاج إلى نشر، أما النموذج العام فيحتاج إلى أكثر من صورة للشيفرة.

نجاح الاختبار يخص الظروف التي اختُبرت، ولا يضمن كل الأجهزة والحسابات والمدخلات.
---
مثال افتراضي: طلبت نشر نموذج يرسل الاستفسارات إليك. فتحه الوكيل على localhost، لكن الصفحة العامة قديمة وخدمة البريد غير موصولة. الملفات جاهزة، لكن النتيجة المطلوبة لم تُتحقق بعد.

العنوان المحلي لا يصبح عاماً تلقائياً. قد تختلف الصلاحيات والإعدادات والخدمات الخارجية. وضّح الناقص دون مشاركة كلمات المرور أو المفاتيح الخاصة.
---
حدّد نتيجة قابلة للملاحظة: «أرسل استفساراً تجريبياً من الرابط العام وتحقق من وصوله إلى وجهة الاختبار المتفق عليها». استخدم بيانات ووجهات تسيطر عليها، دون مراسلة عملاء حقيقيين أو إجراء مشتريات غير مرغوبة.

اتفق على البيئة والنتيجة والدليل. إذا كانت هناك موافقة أو صلاحية ناقصة، فلتبقَ شرطاً معلناً لا خطوة مكتملة.
---
عدّل الطلب التالي بحسب المهمة. احذف النشر إذا كانت التسليمات ملفات فقط.

لقطة الشاشة تثبت المظهر، لكنها لا تثبت وحدها حفظ البيانات أو وصول الإشعار.
---
اذكر النسخة أو الرابط والخطوات والنتيجة المتوقعة والفعلية. أزل المعلومات الحساسة من رسالة الخطأ. اطلب إعادة الخطوات والإبلاغ عن الإصلاح وإعادة الفحص.

ابحث عن أول مرحلة غير متحققة قبل إعادة تثبيت كل شيء. إذا لم يتمكن الوكيل من الوصول إلى الجهاز أو الحساب المستهدف، فوضّح ذلك وأكمل الفحص في البيئة المناسبة.
---
المقال من no-sleep-pika. المراحل الخمس والمثال الافتراضي والنموذج اقتراحات تحريرية، وليست معياراً رسمياً أو ضماناً.

وصفت Anthropic في تجارب الوكلاء طويلة المدة إعلان الإنجاز بعد اختبارات محدودة، وفائدة طلب التحقق من الاستخدام كاملاً. لا يعني ذلك أن كل منتجات الذكاء الاصطناعي تفشل بالطريقة نفسها.
''')

add('vi', 'AI nói “Xong rồi”. Sao vẫn không chạy?',
'Lời báo hoàn tất chưa chứng minh kết quả hoạt động trong môi trường bạn cần. Hãy tách tệp, chạy, kiểm tra, triển khai và thao tác thực tế.',
'Đã xong phần nào?|Năm bước kiểm chứng khác nhau|Chạy ở đó, không chạy ở đây|Thống nhất đích đến trước|Yêu cầu có thể sao chép|Nếu vẫn còn lỗi|Nguồn và phạm vi',
'Tạo tệp|Chạy cục bộ|Qua kiểm tra|Triển khai|Xác minh thao tác',
'''Hãy báo cáo riêng:
1. Tệp đã sửa và vị trí
2. Môi trường thực sự đã chạy
3. Kiểm tra đã làm và kết quả
4. Trạng thái triển khai và URL công khai, nếu có
5. Thao tác người dùng đã xác minh tại đó
6. Phần chưa kiểm tra và điều kiện còn thiếu
Không gọi bước chưa kiểm tra là hoàn tất. Không đưa thông tin bí mật.''', '''
Trước khi yêu cầu làm lại toàn bộ, hãy hỏi “xong” đến đâu. Tệp có thể được tạo nhưng chưa chạy. Bản xem trước cục bộ có thể thay đổi mà trang công khai vẫn cũ. Điều cần biết là đã kiểm tra gì, ở đâu. Không phải AI nào cũng mắc cùng một lỗi.
---
Tạo tệp, chạy chương trình, qua kiểm tra cần thiết, triển khai đúng phiên bản và xác minh thao tác trong môi trường đích là các bước khác nhau. Bản nháp bài viết không cần triển khai; biểu mẫu công khai cần hơn một ảnh mã nguồn.

Kiểm tra thành công chỉ xác nhận điều kiện đã thử, không bảo đảm mọi thiết bị, tài khoản hay dữ liệu nhập.
---
Ví dụ giả định: bạn muốn công bố biểu mẫu gửi yêu cầu đến mình. AI mở trang tại localhost, nhưng trang công khai vẫn cũ và chưa nối dịch vụ email. Tệp đã sẵn sàng, kết quả yêu cầu chưa được xác minh.

Địa chỉ cục bộ không tự trở thành địa chỉ công khai. Quyền, cấu hình và dịch vụ ngoài có thể khác. Nêu điều còn thiếu, không dán mật khẩu hay khóa riêng vào báo cáo.
---
Đặt kết quả quan sát được: “Gửi yêu cầu thử từ URL công khai và xác nhận nơi nhận thử đã thống nhất nhận được.” Dùng dữ liệu thử và nơi nhận bạn kiểm soát; tránh liên hệ khách hàng thật hoặc tạo giao dịch ngoài ý muốn.

Thống nhất môi trường, kết quả và bằng chứng. Quyền truy cập hay phê duyệt còn thiếu phải được báo là điều kiện chưa xong.
---
Điều chỉnh yêu cầu dưới đây cho công việc. Nếu chỉ nhận tệp, bỏ mục triển khai.

Ảnh chụp cho thấy hình thức nhưng không tự chứng minh dữ liệu đã lưu hay thông báo đã đến.
---
Nêu phiên bản hoặc URL, thao tác, kết quả mong đợi và thực tế. Xóa dữ liệu nhạy cảm khỏi lỗi. Yêu cầu tái hiện đúng luồng, báo sửa gì và kiểm tra lại ra sao.

Tìm bước chưa xác minh đầu tiên trước khi cài lại mọi thứ. Nếu AI không truy cập được tài khoản hoặc thiết bị đích, ghi rõ giới hạn và kiểm tra tiếp ở môi trường phù hợp.
---
Bài viết của no-sleep-pika. Năm bước, ví dụ giả định và mẫu yêu cầu là đề xuất biên tập, không phải tiêu chuẩn chính thức hay bảo đảm.

Anthropic mô tả trong thử nghiệm tác nhân dài hạn việc báo xong sau kiểm tra hạn chế và lợi ích của yêu cầu xác minh toàn bộ luồng. Điều đó không chứng minh mọi sản phẩm AI đều lỗi giống nhau.
''')

add('th', 'AI บอกว่า “เสร็จแล้ว” ทำไมยังใช้งานไม่ได้?',
'ข้อความว่าเสร็จแล้วไม่ใช่หลักฐานว่าผลงานใช้ได้ในสภาพแวดล้อมของคุณ แยกการสร้างไฟล์ การรัน การทดสอบ การเผยแพร่ และการใช้งานจริงออกจากกัน',
'เสร็จถึงขั้นไหนแล้ว?|ห้าขั้นที่ต้องแยกกัน|ใช้ได้ที่นั่น แต่ไม่ได้ที่นี่|ตกลงผลลัพธ์ก่อนเริ่ม|คำขอที่คัดลอกได้|ถ้ายังมีปัญหา|แหล่งข้อมูลและขอบเขต',
'สร้างไฟล์|รันในเครื่อง|ผ่านการทดสอบ|เผยแพร่|ตรวจการใช้งาน',
'''กรุณารายงานแยกกัน:
1. ไฟล์ที่แก้และตำแหน่ง
2. สภาพแวดล้อมที่รันจริง
3. การตรวจที่ทำและผลลัพธ์
4. สถานะเผยแพร่และ URL สาธารณะ ถ้าเกี่ยวข้อง
5. ขั้นตอนผู้ใช้ที่ตรวจแล้วในสภาพแวดล้อมนั้น
6. ส่วนที่ยังไม่ได้ตรวจและเงื่อนไขที่เหลือ
อย่าระบุขั้นที่ยังไม่ตรวจว่าเสร็จ และอย่าใส่ข้อมูลลับ''', '''
ก่อนสั่งทำใหม่ทั้งหมด ให้ถามว่า “เสร็จ” หมายถึงถึงขั้นไหน ไฟล์อาจถูกสร้างแต่ยังไม่เคยรัน หรือหน้าตัวอย่างในเครื่องเปลี่ยนแล้วแต่เว็บสาธารณะยังเหมือนเดิม คำถามสำคัญคือได้ตรวจอะไรจริงและที่ไหน ไม่ใช่การกล่าวว่า AI ทุกตัวผิดแบบเดียวกัน
---
การสร้างไฟล์ การรัน การผ่านการทดสอบที่เกี่ยวข้อง การเผยแพร่รุ่นที่ต้องการ และการตรวจขั้นตอนผู้ใช้ในปลายทาง เป็นคนละขั้น ร่างบทความไม่ต้องเผยแพร่ แต่แบบฟอร์มสาธารณะต้องมีมากกว่าภาพโค้ด

ผ่านการทดสอบหมายถึงผ่านเงื่อนไขที่ทดสอบ ไม่ได้รับประกันทุกอุปกรณ์ บัญชี หรือข้อมูลนำเข้า
---
ตัวอย่างสมมติ: คุณขอเผยแพร่แบบฟอร์มที่ส่งคำถามมาหาคุณ AI เปิดหน้าใน localhost แต่หน้าสาธารณะยังเก่าและบริการอีเมลยังไม่เชื่อมต่อ ไฟล์พร้อมแล้ว แต่ผลลัพธ์ที่ขอยังไม่ได้ตรวจ

ที่อยู่ในเครื่องไม่ได้กลายเป็นที่อยู่สาธารณะอัตโนมัติ สิทธิ์ การตั้งค่า และบริการภายนอกอาจต่างกัน ระบุสิ่งที่ขาดโดยไม่ส่งรหัสผ่านหรือคีย์ลับในรายงาน
---
กำหนดผลที่ตรวจได้ เช่น “ส่งคำถามทดสอบจาก URL สาธารณะ แล้วตรวจว่าถึงผู้รับทดสอบที่ตกลงไว้” ใช้ข้อมูลและปลายทางที่ควบคุมได้ ไม่ติดต่อผู้ใช้จริงหรือทำรายการซื้อที่ไม่ต้องการ

ตกลงสภาพแวดล้อม ผลลัพธ์ และหลักฐานก่อน หากยังขาดสิทธิ์หรือการอนุมัติ ต้องรายงานเป็นเงื่อนไขที่เหลือ
---
ปรับคำขอด้านล่างให้เหมาะกับงาน ถ้ารับเพียงไฟล์ให้ตัดขั้นเผยแพร่ออก

ภาพหน้าจอแสดงหน้าตา แต่ลำพังภาพไม่ยืนยันว่าบันทึกข้อมูลหรือส่งการแจ้งเตือนสำเร็จ
---
แจ้งรุ่นหรือ URL ขั้นตอนที่ทำ ผลที่คาดและผลจริง ลบข้อมูลละเอียดอ่อนจากข้อผิดพลาด แล้วขอให้ทำซ้ำขั้นตอนนั้นและรายงานสิ่งที่แก้กับผลตรวจใหม่

หาขั้นแรกที่ยังไม่ได้ยืนยันก่อนติดตั้งใหม่ทั้งหมด หาก AI เข้าอุปกรณ์หรือบัญชีปลายทางไม่ได้ ให้ระบุข้อจำกัดและตรวจต่อในที่ที่เหมาะสม
---
บทความโดย no-sleep-pika ห้าขั้น ตัวอย่างสมมติ และแม่แบบเป็นข้อเสนอด้านบรรณาธิการ ไม่ใช่มาตรฐานทางการหรือการรับประกัน

Anthropic อธิบายการทดลองเอเจนต์ระยะยาวที่ประกาศเสร็จหลังทดสอบจำกัด และประโยชน์ของการขอให้ตรวจตลอดขั้นตอนใช้งาน ไม่ได้แปลว่าผลิตภัณฑ์ AI ทุกตัวจะผิดเหมือนกัน
''')

IMAGE_COPY = {
'en': ('Cartoon illustration of an AI completion report and separate checks of the actual result', 'A completion report and a verified result are different. Check the steps your task requires. AI-generated illustration.'),
'ko': ('AI의 완료 보고와 실제 결과 확인을 구분하는 카툰 삽화', '완료 보고와 결과 확인은 다릅니다. 내 작업에 필요한 단계를 구분해 확인하세요. AI 제작 삽화.'),
'ja': ('AIの完了報告と実際の結果の確認を分けたイラスト', '完了報告と結果の確認は別です。必要な段階を分けて確かめましょう。AI生成イラスト。'),
'zh-CN': ('区分AI完成报告与实际结果验证的卡通插画', '完成报告与结果验证是两回事。分别确认任务需要的步骤。AI生成插画。'),
'zh-TW': ('區分AI完成報告與實際結果驗證的卡通插畫', '完成報告與結果驗證是兩回事。分別確認任務所需的步驟。AI生成插畫。'),
'es': ('Ilustración de un informe de IA y la comprobación del resultado real', 'Informar de la finalización y verificar el resultado son cosas distintas. Comprueba los pasos necesarios. Ilustración generada con IA.'),
'fr': ('Illustration distinguant le rapport de l’IA et la vérification du résultat', 'Un rapport de fin et un résultat vérifié sont différents. Vérifiez les étapes nécessaires. Illustration générée par IA.'),
'de': ('Illustration eines KI-Abschlussberichts und der Prüfung des tatsächlichen Ergebnisses', 'Fertigmeldung und geprüftes Ergebnis sind verschieden. Prüfe die nötigen Schritte. KI-generierte Illustration.'),
'pt-BR': ('Ilustração separando o relato da IA e a verificação do resultado', 'Relatar a conclusão e verificar o resultado são coisas diferentes. Confira as etapas necessárias. Ilustração gerada por IA.'),
'ru': ('Иллюстрация отчёта ИИ и отдельной проверки результата', 'Отчёт о завершении и проверенный результат — разные вещи. Проверьте нужные этапы. Иллюстрация создана ИИ.'),
'id': ('Ilustrasi laporan selesai AI dan pemeriksaan hasil sebenarnya', 'Laporan selesai berbeda dari hasil terverifikasi. Periksa tahap yang diperlukan. Ilustrasi buatan AI.'),
'hi': ('AI की पूर्णता रिपोर्ट और वास्तविक परिणाम की अलग जाँच का कार्टून', 'पूरा होने की रिपोर्ट और सत्यापित परिणाम अलग हैं। जरूरी चरण जाँचें। AI से बनाई गई चित्रकारी।'),
'ar': ('رسم يميز بين تقرير إنجاز الذكاء الاصطناعي والتحقق من النتيجة الفعلية', 'تقرير الإنجاز والنتيجة المتحققة مختلفان. افحص الخطوات المطلوبة. رسم مولّد بالذكاء الاصطناعي.'),
'vi': ('Minh họa phân biệt báo cáo hoàn tất của AI với kiểm chứng kết quả', 'Báo cáo hoàn tất khác với kết quả đã xác minh. Kiểm tra các bước cần thiết. Minh họa tạo bằng AI.'),
'th': ('ภาพการ์ตูนแยกรายงานว่าเสร็จของ AI ออกจากการตรวจผลจริง', 'รายงานว่าเสร็จไม่ใช่ผลที่ตรวจแล้ว ตรวจขั้นตอนที่งานต้องใช้ ภาพสร้างด้วย AI'),
}
for locale, (alt, caption) in IMAGE_COPY.items():
    COPY[locale].update(image_alt=alt, image_caption=caption)

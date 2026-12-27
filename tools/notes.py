"""Short project notes. Numerical results refer to the linked runs."""
GITHUB = 'https://github.com/ALTERLK/'
PAGES = 'https://alterlk.github.io/'

# Each entry pairs a replay with a primary artifact. Text is English, then Chinese.
PROJECTS = {
    'keelson': {
        'name': 'Keelson',
        'stack': 'Python · PowerShell',
        'demo': '?lang={lang}&trace=04-undo-shell#/console',
        'label': ('Replay the edit', '回放文件改动'),
        'summary': (
            'A Windows coding agent. I gave it a folder without a Git repository and asked it to make three changes using only PowerShell.',
            '给 Windows 做的编码助手。我找了个没初始化 Git 的目录，让它只用 PowerShell 改三个文件。'),
        'title': ('What /undo actually restored', '一次 /undo 撤销了什么'),
        'lead': (
            'Halfway through a coding session, the agent tried to inspect its own diff. Git had nothing to show. The folder had never been a repository.',
            '改完文件，Agent 想用 git diff 看看自己做了什么。命令报错了。这个目录从来没建过 Git 仓库。'),
        'blocks': [
            ('p', 'I wanted to find out what would happen if the agent bypassed the editor. I asked it to count the lines in stats.py, write the result to a report, make a backup and append one comment to the original. It did all of that in one PowerShell call.',
             '我想试试，绕过编辑器直接执行命令，撤销还能不能管用。任务很小。数出 stats.py 有多少行，把行数写进报告，复制一份备份，再给原文件加一行注释。Agent 用一次 PowerShell 调用做完了这些事。'),
            ('table',
             [['File', 'PowerShell', 'After /undo'], ['build/report.txt', 'Created', 'Removed'], ['stats_backup.py', 'Created', 'Removed'], ['stats.py', 'Comment added', 'Original restored']],
             [['文件', '命令执行后', '撤销后'], ['build/report.txt', '新建', '移除'], ['stats_backup.py', '新建', '移除'], ['stats.py', '新增注释', '恢复原文']]),
            ('h', 'The snapshot was somewhere else', '快照存在另一个仓库里'),
            ('p', 'Keelson keeps its own Git repository for checkpoints. It took a snapshot before the turn started. That gave it a way to compare the files on disk even though git diff failed in the working folder.',
             'Keelson 在独立的 Git 仓库里管理检查点。开始这一轮之前，它已经给项目文件做过快照。工作目录里的 git diff 虽然失败了，Keelson 仍然能把磁盘上的文件和这份快照逐一比对。'),
            ('p', 'At 21.19 seconds the two tests had passed. At 23.85 seconds, /undo restored the script and removed both new files. A database write or a request sent to a server would still have happened. That distinction matters when deciding which commands to approve.',
             '到第 21.19 秒，两项测试都通过了。第 23.85 秒，/undo 还原脚本，移除了两个新文件。换成写数据库或把请求发到服务器，文件快照就帮不上忙。批准一条命令之前，我会先看它会影响哪里。'),
        ],
        'evidence': ('Original event log', '查看原始事件记录', 'demo/traces/04-undo-shell.jsonl'),
        'video': ('The 23.85-second trace, annotated in 32 seconds. Silent.', '原始运行历时 23.85 秒。这里加了说明字幕，全长 32 秒，无声。'),
    },
    'cortex': {
        'name': 'Cortex',
        'stack': 'Python · Qdrant · TypeScript',
        'demo': '#q=u044&stage=1',
        'label': ('Compare the passages', '对照检索片段'),
        'summary': (
            'A retrieval debugger for document search. I can follow a source through four ranking stages and see exactly where it disappeared.',
            '用来排查文档检索问题。我可以沿着四个阶段追踪一篇指南，看到它从哪一步开始掉出前五。'),
        'title': ('When a rewrite loses the right page', '改写之后，下一道题的来源丢了'),
        'lead': (
            '“Is that version the OpenAPI version?” In the previous turn, someone had set version="2.5.0" in FastAPI. Without that context, “that version” could mean several things.',
            '“这是 OpenAPI 的版本号吗？”上一句说的是 FastAPI 中的 version="2.5.0"。如果只看这句追问，很难知道“这”指什么。'),
        'blocks': [
            ('p', 'The application version is distinct from the OpenAPI version. I knew which FastAPI guide explained this, so I followed the rank of that guide through the recorded run. It was outside the first five twice, fourth after reranking and first after the rewrite.',
             '这里设置的是应用自己的版本号。知道答案后，我把文档里解释这一点的那篇指南找出来，逐步追它的排名。前两次检索都没进前五，重排后排第四，改写后排第一。'),
            ('table',
             [['Question', 'Dense', 'Hybrid', 'Rerank', 'Rewrite'], ['u044 · version', '—', '—', '4', '1'], ['u045 · datetime', '1', '1', '1', '—']],
             [['追问', '向量', '混合', '重排', '改写'], ['u044 · 版本号', '—', '—', '4', '1'], ['u045 · 日期格式', '1', '1', '1', '—']]),
            ('caption', 'Rank of the first expected source. A dash means none appeared in the top five.', '数字是首个标注来源的名次。横线表示前五条里没有标注来源。'),
            ('h','One row further down', '再往下看一行'),
            ('p', 'The next question asks how datetime values appear in requests and responses. The right page was already first. After rewriting, neither of the accepted source pages appeared in the first five results.',
             '下一道题问的是请求和响应里的 datetime 用什么格式。这次指南本来就排在第一。改写后，两篇可接受的来源都没出现在前五。'),
            ('p', 'I keep these examples together because an aggregate score can rise while a perfectly good result disappears. The table measures retrieval. I still need to read the answer and the cited passage to judge whether a reply was useful.',
             '我把这两题放在一起，方便看清总分提高时可能丢掉的东西。这张表只追踪文档排名。回答有没有用，还得把回答和引用原文放在一起读。'),
            ('link', 'Open u045 after rewriting', '打开 u045 改写后的检索结果', PAGES+'cortex/#q=u045&stage=4'),
        ],
        'evidence': ('Evaluation notes', '评测方法和限制', 'docs/evaluation.md'),
    },
    'viewtrace': {
        'name': 'ViewTrace',
        'stack': 'Python · C++ · Unreal Engine',
        'demo': '#case=t066-0&decision=1',
        'label': ('Step through the run', '逐步查看镜头'),
        'summary': (
            'Two cameras use the same vision model. Each gets four moves. The engine checks each submitted photo against the scene.',
            '让同一个视觉模型控制两台相机，各有四步机会。提交的照片交给引擎，按场景中实际可见的目标判分。'),
        'title': ('The camera that never took a photo', '那台没拍下照片的相机'),
        'lead': (
            'I have a picture from a camera that never pressed the shutter. The harness saves what the model sees before every decision. A saved view and a submitted photo are two different events.',
            '我手上有一张没按快门的相机留下的画面。原因很简单。程序会在每次做决定之前，把模型看到的画面存下来。交照片是另外一个动作。'),
        'blocks': [
            ('h','Four decisions in AirSimNH', '在 AirSimNH 里，每台相机有四次机会'),
            ('p','In run t066-0, both cameras predicted the same box around a parked car. A turned 10° at a time. B projected the centre of the box through the camera model and turned 26.6° horizontally in one move. It also adjusted its pitch.',
             '在 t066-0 这组记录里，两台相机起初给停在路边的车画出了相同的框。A 每次转 10°。B 用相机模型把预测框中心换算成角度，一次水平转了 26.6°，同时调整了俯仰角。'),
            ('p','B pressed the shutter on its second move. By the fourth decision, A had a view that passed the engine’s framing check, but the controller exhausted its budget without taking a shot.',
             'B 在第二步按了快门。到了第四次决定，A 的取景已经能通过引擎检查，但控制器用完了机会，没有提交照片。'),
            ('table',
             [['Controller','Completed','Only this one succeeded'], ['Fixed 10° turns', '204 / 256', '2 pairs'], ['Projected turns', '232 / 256', '30 pairs']],
             [['控制方法','完成任务','仅该方法完成'], ['固定转 10°', '204 / 256', '2 组'], ['按预测位置转向','232 / 256','30 组']]),
            ('h','A run that went the other way', '也有固定转角赢的时候'),
            ('p','In t083-3 the projected controller received an empty detection on its third decision. The engine still saw a centred car occupying 521 pixels. The next search used up the remaining opportunity. All 256 pairs came from one map, so I would test other scenes before generalising.',
             '在 t083-3 的第三步，按预测位置转向的那台相机没检测到目标。引擎里，车仍在画面中央，占了 521 个像素。再转一次找车，就来不及了。256 组测试都来自同一张地图，换个场景还得重测。'),
            ('link','Inspect the miss on decision three','看第三步的漏检',PAGES+'viewtrace/#case=t083-3&decision=3'),
        ],
        'video': ('Recorded decision frames with captions. 32 seconds, no audio.', '按决策顺序展示引擎原始画面。32 秒，带字幕，无声。'),
        'evidence': ('All 256 pairs', '全部 256 组对照', 'results/test/paired.csv'),
    },
    'deskroute': {
        'name':'DeskRoute',
        'stack':'Python · vLLM · Ray',
        'demo':'',
        'label':('Inspect request #489','打开请求 #489'),
        'summary':(
            'A router for 50 support queues. I stopped one of two inference workers on a single GPU and followed the requests that had to retry.',
            '给 50 个客服队列做分流。在一张 GPU 上运行两个推理副本，停掉其中一个，追踪需要重试的请求。'),
        'title':('The 2.27 seconds behind request #489', '请求 #489 为什么等了 2.27 秒'),
        'lead':(
            'Two requests arrived 78 milliseconds apart. The later one finished while the earlier one was still waiting for a retry.',
            '两次请求只隔了 78 毫秒。后一条已经完成，前一条还在等重试。'),
        'blocks':[
            ('p','During this drill, I sent 12 requests a second to two workers on one GPU. I stopped one of them while requests were arriving. The verifier could retry a read-only request once on the other worker, within the original ten-second deadline.',
             '这次演练里，我在一张 GPU 上开了两个推理副本，每秒送进 12 个请求，中途停掉其中一个。只读校验请求可以转到另一个副本重试一次，仍受原来 10 秒的截止时间限制。'),
            ('table',
             [['Request','Arrival','Retried','Client time'],['#489','40.753 s','Yes','2,267.9 ms'],['#490','40.832 s','No','49.7 ms']],
             [['请求','到达时间','重试','客户端耗时'],['#489','40.753 秒','是','2,267.9 毫秒'],['#490','40.832 秒','否','49.7 毫秒']]),
            ('caption','Arrival times are relative to the start of the drill. The unrounded gap is 78.353 ms.', '到达时间从演练开始算起。两条请求相隔 78.353 毫秒。'),
            ('h','What the percentile left out','看延迟分位数时容易漏掉什么'),
            ('p','All 1,449 requests returned a valid score. Three needed a retry. The 95th percentile was about 81 ms and the slowest request took 2.27 seconds. This run tested continuity under a particular load. It tells me little about maximum throughput.',
             '1,449 个请求最后都拿到了有效分数，其中三个经过重试。p95 约为 81 毫秒，最慢的请求却等了 2.27 秒。这个结果能说明给定负载下的连续性，推不出服务的吞吐上限。'),
            ('p','A valid score can still produce a wrong route. In a separate routing study, 1,012 additional model calls corrected 19 mistakes and introduced 16. That trade-off is easier to judge with the changed examples in front of you.',
             '拿到分数也可能分错队列。另一项独立的路由实验里，多调用模型 1,012 次，纠正了 19 个错误，也引入了 16 个新错误。把改判的例子逐条摊开看，才好判断这笔开销值不值。'),
            ('link','Review the routing decisions','查看路由实验',PAGES+'deskroute/#routing'),
        ],
        'evidence':('Client event log','客户端逐条记录','reports/continuous.csv'),
    },
    'case-link': {
        'name':'Case Link',
        'stack':'Python · FastAPI · SQLite',
        'demo':'',
        'label':('Review a pair','试着判断一对工单'),
        'summary':(
            'A queue for reviewing possible duplicates. Maintainers can compare two reports before deciding whether to link them.',
            '给维护者排出一队可能重复的工单。先看两边的现象，再决定要不要关联。'),
        'title':('Which ticket gets a second look?', '只够复核一对工单，选哪对？'),
        'lead':(
            'A CSV export for April stops on the 29th. An older issue says the export worker treated the end date as midnight. I’d want to know whether both reports use the same export path before linking them.',
            '一张工单说四月的 CSV 只导出到 29 日。另一张说导出任务把截止时间当成了当天零点。关联之前，我还想知道这两个报表是不是走同一条导出路径。'),
        'blocks':[
            ('p','That pair is one of three fictional examples in Case Link. You can try them without posting a comment or changing an issue. I wanted to see how much a reviewer could tell from the symptoms alone.',
             '这是 Case Link 里三组虚构练习中的一组。你可以直接试，不会发评论，也不会改动任何 Issue。我想知道，维护者光看现象能判断到哪一步。'),
            ('h','Spend the same 360 reviews', '把每种方法的预算都定在 360 次复核'),
            ('p','In a separate ranking experiment, the queue had room for 360 reviews across 7,247 questions. Picture one shortlist with scores of 0.94 and 0.93 and another with 0.88 and 0.73. A rule that looks at the gap picks the second pair first, even though its top score is lower.',
             '在另一次独立的排序实验中，7,247 个问题只给 360 个复核名额。假设第一组前两名得分是 0.94 和 0.93，第二组是 0.88 和 0.73。看分差的规则会先推第二组，尽管它的最高分反而低一点。'),
            ('table',
             [['Ranking rule', 'Labelled matches in 360 reviews'],['Best minus second', '239'], ['Best minus mean of next seven','246'], ['Learned score with cross-encoder','220']],
             [['排序方法','360 次复核命中的标注关联'],['第一名减第二名','239'],['第一名减后七名均值','246'],['使用交叉编码器的学习模型','220']]),
            ('p','These labels tell me how many known links the queue surfaced. They can’t say whether a suggestion saves a maintainer time or sends them towards the wrong fix. I’d keep ordinary triage in place while two reviewers judge the same suggestions without seeing the model scores.',
             '这些数字只告诉我队列找回了多少已知关联。建议能不能帮维护者省时间，会不会把人引向错误的修复，还要另外验证。我会保留原先的处理流程，让两名复核者先独立看同一批建议，暂时隐藏模型分数。'),
        ],
        'evidence':('Decision and results','实验取舍与结果','docs/results.md'),
    },
}

OTHER = [
    ('rotation-check','Rotation Check', 'Frame-by-frame regression tests across five gcsim releases.', '对照 gcsim 的五个发布版本，逐帧复现模拟器里修过的问题。', PAGES+'rotation-check/?case=Y1'),
    ('market-data-replay','Market Data Replay','On this benchmark, building a Parquet cache paid off on the second replay of 48.9 million trades.', '4,887 万笔成交的分钟线重建。实测读到第二次，才抵消建 Parquet 缓存的耗时。', GITHUB+'market-data-replay/blob/main/docs/benchmark.md#when-is-a-cache-worth-building'),
    ('account-review-queue','Account Review Queue','Two rankings compete for the same 4,099 review slots on synthetic application data.', '用合成申请数据，比较同样 4,099 个复核名额下两种模型的选择。', GITHUB+'account-review-queue/blob/main/artifacts/holdout.csv'),
    ('maker-markout','Maker Markout','A hedge simulation where seven fewer switches mattered more than the forecast.', '一次对冲模拟的成本拆分。少切换七次，改变了扣除费用后的结果。', GITHUB+'maker-markout/blob/main/docs/positioning.md#what-paid-for-the-small-lead'),
    ('aftermess','Aftermess','A Python patch checker that missed all four verified defects in its last holdout. The failure analysis is public.', '一个 Python 补丁检查实验。最后一轮留出评测漏掉了全部四个已核实的问题，仓库保留了复盘。', GITHUB+'aftermess'),
    ('cc-free','cc-free','A separate desktop interface for Claude Code on Windows and macOS. Bring your own engine and model provider.', '独立的 Claude Code 桌面界面，支持 Windows 和 macOS。需自行准备引擎和模型服务。', GITHUB+'cc-free'),
]

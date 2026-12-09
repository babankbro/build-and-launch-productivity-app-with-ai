"""Pages of the supplementary guide: GitHub repo, clone, run with node, gh login and token, Vercel, edit and push.

Every screenshot is from a real run on 9 Dec 2569 (shots/guide). Prompts are the exact texts typed into Antigravity.
"""

G = "../shots/guide"

ALLOW = ("กล่อง **Allow** คือ Antigravity ขออนุญาตรันคำสั่งนอกพื้นที่ทดลอง อ่านคำสั่งในกล่องก่อนทุกครั้ง "
         "ถ้าตรงกับที่สั่ง เลือก **1 Yes, allow this time** แล้วกด **Submit** ถ้าไม่ใช่ เลือก **4 No** แล้วพิมพ์บอกสิ่งที่ต้องการ")

P_CREATE = ("โฟลเดอร์นี้คือเว็บตารางห้องประชุม (index.html, style.css, app.js, room-bookings.csv) ช่วยนำขึ้น GitHub: "
            "1) สร้าง repo ใหม่ชื่อ room-schedule-demo แบบ Public ในบัญชีที่ gh เข้าสู่ระบบไว้ ด้วยคำสั่ง gh repo create "
            "2) git init สร้าง commit แรกด้วยข้อความภาษาไทยสั้น ๆ แล้ว push ขึ้น repo นั้นที่กิ่ง main ห้ามแก้ไฟล์ในโฟลเดอร์ "
            "เสร็จแล้วบอกที่อยู่ repo และผลของ git status")
P_CLONE = ("clone โปรเจกต์จาก https://github.com/babankbro/room-schedule-demo.git ลงในโฟลเดอร์นี้ แล้วบอกว่าได้ไฟล์อะไรบ้าง "
           "และโปรเจกต์นี้ต้องรันด้วยคำสั่งใด ยังไม่ต้องรันและยังไม่ต้องแก้ไฟล์")
P_RUN = ("รันเว็บนี้ด้วย node โดยใช้คำสั่ง npx serve ในโฟลเดอร์นี้ ให้เว็บทำงานค้างไว้ แล้วบอกที่อยู่ localhost "
         "ที่ฉันต้องเปิดในเบราว์เซอร์ และบอกวิธีหยุดเว็บเมื่อใช้เสร็จ")
P_STOP = "หยุดเว็บเซิร์ฟเวอร์"
P_EDIT = ('แก้หัวข้อหน้าเว็บใน index.html ทั้ง <title> และ <h1> จาก "ตารางการใช้ห้องประชุมรายสัปดาห์" '
          'เป็น "ตารางการใช้ห้องประชุมรายสัปดาห์ (ฉบับแก้ไข)" ยังไม่ต้อง commit')
P_PUSH = 'commit ด้วยข้อความ "แก้หัวข้อหน้าเว็บ" แล้ว push ขึ้น GitHub'

SRC = "ภาพหน้าจอจริงจาก Antigravity, GitHub และ Vercel · 9 ธ.ค. 2569"


def head(ex, no, title, lead, chips, foot):
    return {"ex": ex, "no_label": "หัวข้อ", "no": no, "chips": chips, "title": title, "lead": lead, "foot": foot, "src": SRC}


def pages(b):
    def shot(name, caption, h=None):
        return b.shot(name, caption, h=h, src_dir=G)

    P = []

    # ---------------------------------------------------------------- 1 cover
    def cover(n, total):
        idx = [
            ("1", "สร้าง repo ใหม่บน GitHub", "2"),
            ("2", "นำไฟล์เข้า repo: add → commit → push", "3"),
            ("3", "clone repo ลงเครื่อง", "4"),
            ("4", "รัน repo ด้วย node (`npx serve`) ผ่าน Antigravity", "5"),
            ("5", "เชื่อม gh กับบัญชี GitHub และสร้าง token", "6–7"),
            ("6", "นำ repo ขึ้น Vercel เป็นเว็บจริง", "8"),
            ("7", "แก้เว็บ → push → ดู Vercel เปลี่ยนเอง", "9–10"),
            ("", "สรุปคำสั่ง และปัญหาที่พบบ่อย", "11"),
        ]
        rows = "".join(f'<tr><td class="p" style="text-align:left;width:22px">{k}</td><td>{b.inline(t)}</td><td class="p">{p}</td></tr>'
                       for k, t, p in idx)
        body = (
            b.sec("เส้นทางของเว็บหนึ่งเว็บ ตั้งแต่ในเครื่องจนออนไลน์", b.flowrow([
                ("โฟลเดอร์", "ไฟล์เว็บในเครื่อง"), ("GitHub", "หัวข้อ 1–2 เก็บโค้ดออนไลน์"), ("clone", "หัวข้อ 3 ดึงลงอีกเครื่อง"),
                ("localhost", "หัวข้อ 4 รันดูในเครื่อง"), ("Vercel", "หัวข้อ 6 เว็บจริง .vercel.app"), ("push", "หัวข้อ 7 เว็บอัปเดตเอง")]))
            + '<div class="grid2">'
            + b.sec("คำศัพท์ที่ใช้ในคู่มือ", b.table(["คำ", "ความหมาย"], [
                ["**repo**", "โฟลเดอร์โปรเจกต์บน GitHub ที่เก็บประวัติการแก้ทุกครั้ง"],
                ["**commit**", "บันทึกสถานะไฟล์หนึ่งรุ่น พร้อมข้อความว่าแก้อะไร"],
                ["**push**", "ส่ง commit จากเครื่องขึ้น GitHub"],
                ["**clone**", "คัดลอก repo จาก GitHub ลงเครื่องพร้อมประวัติ"],
                ["**gh**", "GitHub CLI โปรแกรมที่ login บัญชี GitHub ให้ git และ Antigravity"],
                ["**token**", "รหัสสำหรับโปรแกรม ใช้แทนการ login ผ่านเบราว์เซอร์"],
                ["**deploy**", "นำเว็บขึ้นเซิร์ฟเวอร์จริงให้ทุกคนเปิดได้"],
                ["**localhost**", "เว็บที่รันอยู่ในเครื่องเรา เปิดได้เฉพาะเครื่องนี้"]]))
            + b.sec("สิ่งที่ต้องมีก่อนเริ่ม", b.table(["เครื่องมือ", "ตรวจด้วย"], [
                ["Git", "`git --version`"], ["Node.js", "`node -v`"], ["GitHub CLI", "`gh --version`"],
                ["บัญชี GitHub ที่ login gh แล้ว", "`gh auth status` (หัวข้อ 5)"],
                ["บัญชี Vercel", "สมัครที่ vercel.com ด้วย **Continue with GitHub**"],
                ["Antigravity", "เปิดโฟลเดอร์งานได้ และพิมพ์แชตได้"]])
                + '<div style="height:2.4mm"></div>' + b.note(
                    "ถ้า `gh auth status` บอกว่ายังไม่ได้ login ให้ทำหัวข้อ 5 ก่อน แล้วกลับมาเริ่มหัวข้อ 1", "note", "ก่อนเริ่ม"))
            + "</div>"
            + b.sec("สารบัญ", f'<table class="idx">{rows}</table>')
            + b.note(ALLOW, "tip", "เจอกล่องนี้บ่อย")
            + b.note("ทุกขั้นในคู่มือถ่ายจากการทำจริงกับ repo ตัวอย่าง `room-schedule-demo` และเว็บ https://room-schedule-demo.vercel.app "
                     "ผู้เรียนเปลี่ยนชื่อ repo และชื่อบัญชีเป็นของตนเอง", "tip", "วิธีอ่าน")
        )
        return (f'<section class="page cover e0">{b.top(n, total)}'
                '<div class="hero"><p class="eyebrow"><span>คู่มือเสริม</span>ใช้คู่กับคู่มืออบรมวันที่ 1 · สร้างเว็บด้วย Antigravity</p>'
                '<h1>GitHub และ Vercel ทีละคลิก<br>สร้าง repo · clone · รัน · push · ขึ้นเว็บจริง</h1>'
                '<h2>7 หัวข้อ · ลำดับการกดทุกขั้น · ภาพหน้าจอจริงจาก Antigravity, GitHub และ Vercel</h2></div>'
                f'<div class="body">{body}</div>'
                '<div class="foot"><span>Build and Launch Productivity App with AI · ศูนย์ CEAi</span>'
                '<span>ถ่ายภาพเมื่อ 9 ธ.ค. 2569 · ข้อมูลในเว็บตัวอย่างเป็นข้อมูลจำลอง</span></div></section>')

    P.append({"html": cover})

    # ---------------------------------------------------------------- 2 topic 1: create repo
    d = head(1, "1 / 7", "สร้าง repo ใหม่บน GitHub",
             "repo คือโฟลเดอร์โปรเจกต์ที่เก็บบน GitHub พร้อมประวัติการแก้ทุกครั้ง ใช้แบ่งปันงานและเป็นต้นทางให้ Vercel นำขึ้นเว็บ<br>"
             "ทาง A ให้ Antigravity สร้างด้วยคำสั่ง `gh repo create` ไม่ต้องสลับหน้าจอ · ทาง B สร้างเองบนเว็บ GitHub ได้ผลเหมือนกัน",
             [("ex", "GitHub"), ("gold", "ประมาณ 5 นาที")], "ถัดไป → หัวข้อ 2 นำไฟล์เข้า repo")
    d["body"] = (
        b.goal("ได้ repo `room-schedule-demo` แบบ Public บน GitHub ที่มีไฟล์เว็บครบ (คำสั่งเดียวทำหัวข้อ 1 และ 2 ให้พร้อมกัน)")
        + '<div class="grid2">'
        + b.sec("ลำดับการกด · ทาง A ใน Antigravity", b.steps([
            "เปิด Antigravity → **Open Folder** → เลือกโฟลเดอร์เว็บ (ตัวอย่าง `room-schedule-demo`)",
            "คลิกช่องแชตด้านล่าง วางคำสั่งในกรอบสีน้ำเงิน แล้วกด **Enter**",
            "กล่อง **Allow** `gh auth status` ขึ้น → เลือก **1 Yes, allow this time** → **Submit**",
            "กล่อง **Allow** `gh repo create … --push` ขึ้น → ทำแบบเดียวกัน",
            "AI ตอบที่อยู่ repo → คลิกลิงก์เพื่อเปิดดูใน GitHub"]))
        + b.sec("ลำดับการกด · ทาง B บนเว็บ GitHub", b.steps([
            "เข้า github.com → ปุ่ม **+** มุมขวาบน → **New repository**",
            "ช่อง **Repository name** พิมพ์ `room-schedule-demo`",
            "เลือก **Public** · ไม่ติ๊ก **Add a README** เพราะจะส่งไฟล์จากเครื่องเข้าไป",
            "กด **Create repository** → คัดลอก URL ที่ลงท้าย `.git` ไปใช้ในหัวข้อ 2"]))
        + "</div>"
        + b.prompt_raw("พิมพ์คำสั่งนี้ใน Antigravity · หัวข้อ 1–2", P_CREATE, "เปลี่ยนชื่อ repo เป็นของท่าน")
        + '<div class="grid2">'
        + shot("g1b-allow-gh-status.png", "กดครั้งที่ 1: อนุญาต `gh auth status` ตรวจบัญชี")
        + shot("g1c-allow-repo-create.png", "กดครั้งที่ 2: อนุญาต `gh repo create` สร้าง repo และ push", h=58)
        + "</div>"
        + '<div class="g46">'
        + shot("g1d-repo-created.png", "ผล: ที่อยู่ repo · commit แรก `331217f` · `git status` สะอาด")
        + b.issues([("`gh` is not recognized", "ยังไม่ได้ติดตั้ง GitHub CLI ติดตั้งตามคู่มือติดตั้งเครื่องมือ แล้วปิดเปิด Antigravity ใหม่"),
                    ("AI บอกว่า `not logged in`", "ทำหัวข้อ 5 login gh ก่อน แล้วสั่งคำสั่งเดิมอีกครั้ง"),
                    ("`Name already exists on this account`", "มี repo ชื่อนี้แล้ว เปลี่ยนชื่อในคำสั่ง เช่น `room-schedule-demo-2`")])
        + "</div>"
    )
    P.append(d)

    # ---------------------------------------------------------------- 3 topic 2: add files
    d = head(1, "2 / 7", "นำไฟล์เข้า repo: add → commit → push",
             "การส่งไฟล์ขึ้น GitHub มี 3 จังหวะ: `git add` เลือกไฟล์ · `git commit` บันทึกเป็นรุ่นพร้อมข้อความ · `git push` ส่งขึ้น GitHub<br>"
             "คำสั่งในหัวข้อ 1 ให้ AI ทำ 3 จังหวะนี้แล้ว หน้านี้อธิบายว่า AI รันอะไร และวิธีส่งไฟล์รอบถัดไปเมื่อแก้งาน",
             [("ex", "GitHub"), ("gold", "ทำทุกครั้งที่แก้ไฟล์")], "ถัดไป → หัวข้อ 3 clone repo")
    d["body"] = (
        b.sec("สามจังหวะของการส่งไฟล์", b.flowrow([
            ("แก้ไฟล์", "ในโฟลเดอร์งาน"), ("git add", "เลือกไฟล์ที่จะบันทึก"), ("git commit", "บันทึกรุ่น + ข้อความ"),
            ("git push", "ส่งขึ้น GitHub"), ("GitHub", "เห็นไฟล์และประวัติ")]))
        + '<div class="g46"><div class="col">'
        + b.cmd("คำสั่งเทียบเท่าที่ AI รันให้ (ครั้งแรก)",
                "git init\ngit add .\ngit commit -m \"เริ่มต้นโปรเจกต์เว็บตารางห้องประชุม\"\n"
                "gh repo create room-schedule-demo --public --source . --push")
        + b.cmd("ครั้งถัดไป เมื่อแก้ไฟล์แล้ว", "git add .\ngit commit -m \"แก้หัวข้อหน้าเว็บ\"\ngit push")
        + b.sec("ลำดับการกด · ส่งไฟล์รอบถัดไปด้วย Antigravity", b.steps([
            "แก้ไฟล์ให้เสร็จ และตรวจในเครื่องก่อน (หัวข้อ 4)",
            "พิมพ์ในแชต `commit ด้วยข้อความ \"…\" แล้ว push ขึ้น GitHub`",
            "กล่อง **Allow** `git push` → **1 Yes, allow this time** → **Submit**",
            "เปิดหน้า repo บน GitHub กด **F5** เห็นข้อความ commit ใหม่ด้านบน"]))
        + '</div><div class="col">'
        + shot("g2a-repo-files.png", "repo บน GitHub หลัง push ครั้งแรก: 6 ไฟล์ และข้อความ commit")
        + b.sec("ทาง B · อัปโหลดผ่านเว็บ GitHub", b.steps([
            "เปิดหน้า repo → **Add file** → **Upload files**",
            "ลากไฟล์ทั้งหมดจากโฟลเดอร์มาวาง",
            "ช่อง **Commit changes** พิมพ์ข้อความสั้น ๆ → กด **Commit changes**"]))
        + b.note("ทาง B เหมาะกับไฟล์ไม่กี่ไฟล์ ถ้ามีโฟลเดอร์ย่อยหรือแก้บ่อย ใช้ทาง A", "tip", "เลือกทาง")
        + "</div></div>"
        + '<div class="grid2">'
        + b.check(["หน้า repo แสดงไฟล์ครบ 6 ไฟล์", "เห็นข้อความ commit ภาษาไทยที่ตั้งไว้", "`git status` ตอบ `nothing to commit, working tree clean`"])
        + b.note("ห้าม push ไฟล์ลับ เช่น `.env` รหัสผ่าน หรือ token ให้ใส่ชื่อไฟล์เหล่านี้ใน `.gitignore` ก่อน commit "
                 "ถ้า push ไปแล้ว การลบไฟล์ภายหลังไม่พอ ต้องเปลี่ยนรหัสนั้นทิ้ง", "note", "ข้อควรระวัง")
        + "</div>"
        + '<div class="grid2">'
        + b.sec("ดูประวัติว่าแก้อะไรไปบ้าง", b.steps([
            "หน้า repo บน GitHub → คลิก **Commits** (ไอคอนนาฬิกาเหนือรายการไฟล์)",
            "คลิกข้อความ commit ที่ต้องการ",
            "บรรทัด **สีแดง** คือของเดิมที่ถูกลบ บรรทัด **สีเขียว** คือของใหม่",
            "ในเครื่องสั่ง AI ว่า `แสดงประวัติ commit` หรือพิมพ์ `git log --oneline`"]))
        + '<div class="col">'
        + b.cmd("git log --oneline (ผลจริงหลังจบหัวข้อ 7)", "7798515 แก้หัวข้อหน้าเว็บ\n331217f เริ่มต้นโปรเจกต์เว็บตารางห้องประชุม")
        + b.note("หนึ่ง commit ควรเป็นงานเรื่องเดียว และข้อความบอกว่าแก้อะไร เช่น `แก้หัวข้อหน้าเว็บ` ไม่ใช่ `update`", "tip", "ข้อความ commit ที่ดี")
        + "</div></div>"
    )
    P.append(d)

    # ---------------------------------------------------------------- 4 topic 3: clone
    d = head(3, "3 / 7", "clone repo ลงเครื่อง",
             "clone คือการคัดลอก repo จาก GitHub ลงเครื่องพร้อมประวัติทั้งหมด ใช้เมื่อเปลี่ยนเครื่อง หรือเริ่มงานจาก template ของผู้อื่น<br>"
             "โฟลเดอร์ที่ clone มา push กลับได้ทันที ถ้าบัญชีที่ login gh มีสิทธิ์ใน repo นั้น",
             [("ex", "GitHub → เครื่อง"), ("gold", "ประมาณ 3 นาที")], "ถัดไป → หัวข้อ 4 รันด้วย node")
    d["body"] = (
        b.goal("ได้โฟลเดอร์ `clone-test` ที่มีไฟล์ครบเหมือนบน GitHub และรู้คำสั่งที่ใช้รันโปรเจกต์")
        + '<div class="g46"><div class="col">'
        + b.sec("ลำดับการกด", b.steps([
            "เปิดหน้า repo บน GitHub → กดปุ่มสีเขียว **Code**",
            "แท็บ **Local** → **HTTPS** → กดไอคอนคัดลอกท้าย URL",
            "สร้างโฟลเดอร์ว่างใหม่ (ตัวอย่าง `clone-test`) → เปิดใน Antigravity ด้วย **Open Folder**",
            "วางคำสั่งในกรอบสีน้ำเงิน แทน URL ด้วยที่คัดลอกมา → **Enter**",
            "กล่อง **Allow** `git clone` → **1 Yes, allow this time** → **Submit**",
            "อ่านรายชื่อไฟล์และคำสั่งรันที่ AI ตอบ"]))
        + b.cmd("คำสั่งเทียบเท่าใน Terminal", "git clone https://github.com/babankbro/room-schedule-demo.git")
        + '</div><div class="col">'
        + shot("g3a-code-button.png", "ปุ่ม **Code** → HTTPS → ไอคอนคัดลอก URL", h=62)
        + "</div></div>"
        + b.prompt_raw("พิมพ์คำสั่งนี้ใน Antigravity · หัวข้อ 3", P_CLONE, "เปลี่ยน URL เป็น repo ของท่าน")
        + '<div class="grid2">'
        + shot("g3c-allow-clone.png", "กล่อง Allow สำหรับ `git clone`")
        + shot("g3d-clone-reply.png", "ผล: ได้ 6 ไฟล์ และ AI บอกให้รันด้วย `npx serve`")
        + "</div>"
        + b.issues([("ไฟล์ไปอยู่ในโฟลเดอร์ซ้อน `clone-test/room-schedule-demo`", "ปกติของ `git clone` ถ้าต้องการให้ลงโฟลเดอร์ปัจจุบัน สั่งว่า clone ลงโฟลเดอร์นี้ หรือใช้ `git clone URL .`"),
                    ("`Repository not found`", "URL ผิด หรือ repo เป็น Private และบัญชีที่ login ไม่มีสิทธิ์")])
    )
    P.append(d)

    # ---------------------------------------------------------------- 5 topic 4: run with node
    d = head(3, "4 / 7", "รัน repo ด้วย node ผ่าน Antigravity",
             "เว็บที่อ่านไฟล์ CSV ต้องเปิดผ่านเว็บเซิร์ฟเวอร์ ดับเบิลคลิก `index.html` ไม่ได้ เพราะเบราว์เซอร์กันการอ่านไฟล์จาก `file://`<br>"
             "Node.js มีคำสั่ง `npx serve` เปิดเว็บเซิร์ฟเวอร์ชั่วคราวที่ `http://localhost:3000` โดยไม่ต้องติดตั้งอะไรเพิ่มในโปรเจกต์",
             [("ex", "Node.js · npx serve"), ("gold", "ประมาณ 3 นาที")], "ถัดไป → หัวข้อ 5 เชื่อม gh และ token")
    d["body"] = (
        b.prompt_raw("พิมพ์คำสั่งนี้ใน Antigravity · หัวข้อ 4", P_RUN)
        + '<div class="g46"><div class="col">'
        + b.sec("ลำดับการกด", b.steps([
            "เปิดโฟลเดอร์ที่ clone มาใน Antigravity → วางคำสั่งด้านบน → **Enter**",
            "กล่อง **Allow** `npx --yes serve` → **1 Yes, allow this time** → **Submit**",
            "ถ้าขึ้นกล่องซ้ำเป็น `npx.cmd` แปลว่า AI แก้ปัญหา PowerShell ให้เอง → อนุญาตอีกครั้ง",
            "AI ตอบลิงก์ `http://localhost:3000` → คลิกลิงก์ หรือพิมพ์ในเบราว์เซอร์",
            "ใช้เสร็จ พิมพ์ในแชต `หยุดเว็บเซิร์ฟเวอร์`"]))
        + '</div><div class="col">'
        + shot("g4a-allow-npx.png", "กล่อง Allow แรก: `npx --yes serve`", h=40)
        + "</div></div>"
        + '<div class="grid2">'
        + shot("g4c-allow-npx-cmd.png", "AI เปลี่ยนเป็น `npx.cmd` เมื่อ PowerShell บล็อก `npx.ps1`")
        + shot("g4d-run-reply.png", "ผล: ที่อยู่ localhost และวิธีหยุดเว็บ 2 วิธี")
        + "</div>"
        + '<div class="g64">'
        + shot("g4b-localhost.png", "เว็บที่ `http://localhost:3000` อ่าน CSV ได้ครบ 40 รายการ")
        + '<div class="col">'
        + shot("g4e-stop-server.png", "สั่ง `หยุดเว็บเซิร์ฟเวอร์` แล้ว AI ปิดพอร์ต 3000 ให้")
        + b.issues([("`npx.ps1 cannot be loaded`", "PowerShell ห้ามรันสคริปต์ ใช้ `npx.cmd serve` แทน"),
                    ("`port 3000 is in use`", "มีเว็บอื่นรันค้าง สั่งหยุดก่อน หรือใช้พอร์ตที่ serve เสนอ")])
        + "</div></div>"
    )
    P.append(d)

    # ---------------------------------------------------------------- 6 topic 5a: gh login
    d = head(2, "5 / 7", "เชื่อม gh กับบัญชี GitHub แล้วสั่ง push",
             "gh (GitHub CLI) ทำให้ git และ Antigravity ใช้บัญชี GitHub ได้ เช่น สร้าง repo และ push โดยไม่ต้องกรอกรหัสทุกครั้ง<br>"
             "login ครั้งเดียวต่อเครื่อง วิธีเบราว์เซอร์ง่ายที่สุด ถ้าเปิดเบราว์เซอร์ไม่ได้หรือใช้เครื่องร่วมกัน ใช้ token ในหน้าถัดไป",
             [("ex", "GitHub CLI"), ("gold", "ทำครั้งเดียวต่อเครื่อง")], "ถัดไป → สร้าง token")
    d["body"] = (
        b.sec("ขั้นที่ 1 · ตรวจว่าเชื่อมแล้วหรือยัง", b.steps([
            "เปิด **Windows PowerShell** หรือ Terminal ใน Antigravity",
            "พิมพ์ `gh auth status` → **Enter**",
            "เห็น **✓ Logged in to github.com account …** และ scope มี `repo` = พร้อมใช้ ข้ามไปขั้นที่ 3"]))
        + shot("g5a-gh-status.png", "เครื่องที่เชื่อมแล้ว: ชื่อบัญชี โปรโตคอล https และ scope `gist` `read:org` `repo`")
        + b.sec("ขั้นที่ 2 · login ครั้งแรก (วิธีเบราว์เซอร์)", '<div class="grid2">' + b.steps([
            "พิมพ์ `gh auth login` → **Enter**",
            "**Where do you use GitHub?** → เลือก **GitHub.com** ด้วยลูกศร → **Enter**",
            "**preferred protocol** → **HTTPS**",
            "**Authenticate Git with your GitHub credentials?** → **Y**",
            "**How would you like to authenticate?** → **Login with a web browser**"]) + b.steps([
            "จดรหัส 8 ตัวที่ขึ้นบนจอ (one-time code) → กด **Enter**",
            "เบราว์เซอร์เปิดหน้า `github.com/login/device` → วางรหัส → **Continue**",
            "กด **Authorize github** ยืนยันด้วยรหัสผ่านหรือ passkey ของท่านเอง",
            "กลับ Terminal เห็น **✓ Logged in as …** แล้วตรวจซ้ำด้วย `gh auth status`"]) + "</div>")
        + shot("g5b-gh-login.png", "คำถามแรกของ `gh auth login`")
        + '<div class="g64"><div class="col">'
        + b.sec("ขั้นที่ 3 · สั่ง push", b.cmd("ให้ git ใช้สิทธิ์ของ gh แล้ว push", "gh auth setup-git\ngit push")
                + '<div style="height:2mm"></div>'
                + b.note("ใน Antigravity พิมพ์ `push ขึ้น GitHub` แล้วอนุญาตกล่อง `git push` ได้ผลเหมือนกัน (ภาพในหัวข้อ 7)", "tip", "ทางลัด"))
        + '</div><div class="col">'
        + b.issues([("Antigravity รัน `gh auth login` แล้วค้าง", "คำสั่งนี้ต้องตอบคำถาม ให้พิมพ์ใน Terminal เอง"),
                    ("push แล้ว `403` หรือ `Permission denied`", "บัญชีที่ login ไม่มีสิทธิ์ใน repo ตรวจชื่อด้วย `gh auth status`"),
                    ("มีหลายบัญชี", "`gh auth switch` เลือกบัญชีที่ใช้")])
        + "</div></div>"
    )
    P.append(d)

    # ---------------------------------------------------------------- 7 topic 5b: token
    d = head(2, "5 / 7", "สร้าง token ให้ gh (Personal access token แบบ classic)",
             "token คือรหัสสำหรับโปรแกรม ใช้แทนการ login ผ่านเบราว์เซอร์ เหมาะกับเครื่องที่เปิดเบราว์เซอร์ไม่ได้ หรือเครื่องที่ใช้ร่วมกัน<br>"
             "token มีสิทธิ์ตาม scope ที่ติ๊ก จึงเลือกเท่าที่ gh ต้องใช้ (`repo` `read:org` `gist`) ตั้งวันหมดอายุ และห้ามส่งต่อให้ใคร",
             [("ex", "GitHub Settings"), ("gold", "ประมาณ 5 นาที")], "ถัดไป → หัวข้อ 6 นำขึ้น Vercel")
    d["body"] = (
        '<div class="g64"><div class="col">'
        + b.sec("ลำดับการกด", b.steps([
            "github.com → รูปโปรไฟล์มุมขวาบน → **Settings**",
            "เมนูซ้ายล่างสุด → **Developer settings**",
            "**Personal access tokens** → **Tokens (classic)** → **Generate new token** → **Generate new token (classic)**",
            "ช่อง **Note** ตั้งชื่อให้จำได้ เช่น `gh-workshop` · **Expiration** เลือก **7** หรือ **30 days**",
            "ติ๊ก **repo** · **read:org** (อยู่ใต้ admin:org) · **gist** ไม่ต้องติ๊กอย่างอื่น",
            "เลื่อนลงล่างสุด กด **Generate token**",
            "กดไอคอนคัดลอก token ที่ขึ้นต้น `ghp_` ทันที GitHub แสดงครั้งเดียว",
            "Terminal: `gh auth login` → GitHub.com → HTTPS → Y → **Paste an authentication token** → วาง → **Enter**",
            "ตรวจด้วย `gh auth status` เห็นชื่อบัญชีและ scope ครบ"]))
        + b.cmd("อีกวิธี: ส่ง token จากไฟล์ (ลบไฟล์ทิ้งทันทีหลังใช้)", "gh auth login --with-token < token.txt\ndel token.txt")
        + '</div><div class="col">'
        + shot("g5c-token-form.png", "ฟอร์ม New personal access token (classic): Note และ Expiration", h=96)
        + "</div></div>"
        + '<div class="g64">'
        + shot("g5d-token-scopes.png", "ติ๊ก scope `repo` `read:org` `gist`", h=92)
        + '<div class="col">'
        + shot("g5e-token-generate.png", "ปุ่ม **Generate token** ท้ายหน้า")
        + b.note("ห้ามวาง token ในแชต AI ในไฟล์โปรเจกต์ หรือ commit ขึ้น GitHub ถ้าหลุด ให้กด **Delete** ที่หน้า Tokens (classic) ทันที "
                 "เครื่องที่ใช้ร่วมกัน เมื่อเสร็จงานให้พิมพ์ `gh auth logout`", "note", "ความปลอดภัย")
        + b.note("ภาพในหน้านี้กรอกฟอร์มให้ดูเท่านั้น ไม่ได้กด Generate จริง", "tip", "หมายเหตุ")
        + "</div></div>"
    )
    P.append(d)

    # ---------------------------------------------------------------- 8 topic 6: vercel
    d = head(1, "6 / 7", "นำ repo ขึ้น Vercel เป็นเว็บจริง",
             "Vercel นำ repo บน GitHub ขึ้นเป็นเว็บที่ทุกคนเปิดได้ ที่อยู่ `ชื่อโปรเจกต์.vercel.app` ฟรีในแผน Hobby<br>"
             "เมื่อเชื่อม repo แล้ว ทุกครั้งที่ push ขึ้นกิ่ง main Vercel จะ deploy ใหม่ให้เอง (หัวข้อ 7)",
             [("ex", "Vercel"), ("gold", "ประมาณ 5 นาที")], "ถัดไป → หัวข้อ 7 แก้เว็บแล้ว push")
    d["body"] = (
        '<div class="g64"><div class="col">'
        + b.sec("ลำดับการกด", b.steps([
            "เข้า vercel.com → **Log In** → **Continue with GitHub** ใช้บัญชีเดียวกับ repo",
            "หน้า Dashboard กด **Create New** มุมขวาบน → **Project** (หรือ **Import** ในกล่อง New repositories detected)",
            "หน้า **Import Git Repository** กด **Import** ที่แถว `room-schedule-demo`",
            "ไม่เห็น repo: กด **Adjust GitHub App Permissions** แล้วอนุญาต repo นั้น",
            "หน้า **New Project** ตรวจ Project Name · Application Preset **Other** · Root Directory `./`",
            "กด **Deploy** รอไม่กี่วินาที จนขึ้น **Deployed to Production**",
            "กด **Visit** เปิดเว็บจริง คัดลอกที่อยู่ส่งให้ผู้อื่นได้"]))
        + shot("g6a-vercel-create-new.png", "Dashboard: **Create New** มุมขวาบน หรือ **Import**")
        + '</div><div class="col">'
        + shot("g6b-vercel-import-list.png", "กด **Import** ที่ repo ของงาน")
        + shot("g6c-vercel-configure.png", "ตรวจค่าแล้วกด **Deploy**", h=72)
        + "</div></div>"
        + '<div class="g37">'
        + shot("g6d-vercel-deployed.png", "**Deployed to Production** → **Visit**", h=60)
        + '<div class="col">'
        + shot("g6e-live-site.png", "เว็บจริงที่ `https://room-schedule-demo.vercel.app`")
        + b.issues([("เปิดเว็บแล้ว 404", "`index.html` ต้องอยู่ที่ Root Directory ถ้าอยู่ในโฟลเดอร์ย่อย ให้แก้ Root Directory"),
                    ("ข้อมูล CSV ไม่ขึ้น แต่ในเครื่องขึ้น", "Vercel แยกตัวพิมพ์เล็กใหญ่ ชื่อไฟล์ในโค้ดต้องตรงกับชื่อไฟล์จริง")])
        + "</div></div>"
    )
    P.append(d)

    # ---------------------------------------------------------------- 9 topic 7a: edit
    d = head(3, "7 / 7", "แก้เว็บใน Antigravity แล้วตรวจในเครื่องก่อน push",
             "เมื่อ repo เชื่อมกับ Vercel แล้ว งานประจำมีแค่ แก้ → ดูในเครื่อง → commit และ push ไม่ต้องกด Deploy เอง<br>"
             "สั่งแก้กับ commit แยกกัน 2 คำสั่ง เพื่อให้มีจังหวะตรวจผลที่ localhost ก่อนส่งขึ้นเว็บจริง",
             [("ex", "แก้ → ตรวจ"), ("gold", "ขั้นที่ 1 จาก 2")], "ถัดไป → push และดู Vercel เปลี่ยน")
    d["body"] = (
        b.goal("เปลี่ยนหัวข้อหน้าเว็บเป็น `ตารางการใช้ห้องประชุมรายสัปดาห์ (ฉบับแก้ไข)` และเห็นผลที่ localhost ก่อน")
        + b.sec("ลำดับการกด", b.steps([
            "เปิด Antigravity ที่โฟลเดอร์ที่ clone มา (ตัวอย่าง `clone-test`) และให้ `npx serve` รันอยู่ (หัวข้อ 4)",
            "วางคำสั่งแก้ในกรอบสีน้ำเงิน ต่อท้ายว่า **ยังไม่ต้อง commit** → **Enter**",
            "อ่านคำตอบ: ไฟล์ใด บรรทัดใด กด **Review** ดูส่วนที่เปลี่ยนได้",
            "รีเฟรช `http://localhost:3000` ด้วย **F5** ตรวจว่าหัวข้อเปลี่ยนตามที่สั่ง",
            "ถ้ายังไม่ถูก สั่งแก้ต่อจนพอใจ แล้วไปหน้าถัดไป"]))
        + b.prompt_raw("คำสั่งที่ 1 · แก้เว็บ", P_EDIT)
        + shot("g7b-edit-reply.png", "AI แก้ 2 บรรทัด (`<title>` และ `<h1>`) · 1 file changed +2 −2 · ยังไม่ commit")
        + shot("g7-localhost-edited.jpg", "ที่ localhost หัวข้อเปลี่ยนแล้ว แต่เว็บจริงยังเป็นแบบเดิม", h=62)
        + b.note("คำว่า **ยังไม่ต้อง commit** ทำให้ AI แก้ไฟล์อย่างเดียว เราจึงตรวจก่อนได้ ถ้าไม่ใส่ AI บางครั้ง commit และ push ต่อเลย", "tip", "ทำไมแยก 2 คำสั่ง")
    )
    P.append(d)

    # ---------------------------------------------------------------- 10 topic 7b: push and vercel
    d = head(3, "7 / 7", "push แล้วดู Vercel เปลี่ยนเว็บจริงให้เอง",
             "เมื่อ push ขึ้นกิ่ง main Vercel เห็น commit ใหม่ แล้ว build และเปลี่ยนเว็บจริงให้ภายในประมาณ 1 นาที<br>"
             "ตรวจได้ 2 ที่: เครื่องหมาย ✓ ข้าง commit ในหน้า Commits ของ GitHub และหัวข้อบนเว็บ `.vercel.app` ที่เปลี่ยนตาม",
             [("ex", "push → Vercel"), ("gold", "ขั้นที่ 2 จาก 2")], "ถัดไป → สรุปคำสั่ง")
    d["body"] = (
        b.prompt_raw("คำสั่งที่ 2 · commit และ push", P_PUSH)
        + '<div class="grid2">'
        + b.sec("ลำดับการกด", b.steps([
            "วางคำสั่งที่ 2 → **Enter**",
            "กล่อง **Allow push commit to GitHub?** `git push` → **1 Yes, allow this time** → **Submit**",
            "AI ตอบหมายเลข commit (`7798515`) และ `main -> origin/main`",
            "รอประมาณ 1 นาที เปิด GitHub → repo → **Commits** เห็น ✓ 1/1 คือ Vercel deploy ผ่าน",
            "เปิด `https://room-schedule-demo.vercel.app` กด **F5** หัวข้อเปลี่ยนแล้ว"]))
        + shot("g7d-allow-push.png", "กล่อง Allow สำหรับ `git push`")
        + "</div>"
        + '<div class="grid2">'
        + shot("g7e-push-reply.png", "ผล: commit `7798515` และ push `331217f..7798515`")
        + shot("g7f-github-commits.png", "หน้า Commits ของ repo: ✓ 1/1 ข้าง commit ใหม่ คือ Vercel deploy ผ่าน")
        + "</div>"
        + shot("g7g-live-before-after.png", "เว็บจริงก่อนและหลัง push: Vercel deploy ใหม่เองโดยไม่ต้องกดอะไรใน Vercel")
        + b.issues([("เว็บจริงยังเป็นแบบเดิม", "รอ 1–2 นาที แล้วกด **Ctrl+F5** เพื่อล้าง cache ของเบราว์เซอร์"),
                    ("หน้า Commits ขึ้น ✗ สีแดง", "Vercel build ไม่ผ่าน เปิด Vercel → โปรเจกต์ → **Deployments** อ่าน log แล้วคัดลอกข้อความ error ให้ AI แก้"),
                    ("push แล้ว `rejected` (fetch first)", "บน GitHub มี commit ใหม่กว่า สั่ง AI ให้ `git pull` ก่อน แล้ว push อีกครั้ง")])
    )
    P.append(d)

    # ---------------------------------------------------------------- 11 summary
    P.append({
        "ex": 0, "no_label": "ท้ายเล่ม", "no": "สรุป", "chips": [("gold", "เก็บไว้ดูตอนทำงานจริง")],
        "title": "สรุปคำสั่ง และรายการตรวจก่อนส่งงาน",
        "lead": "ทุกงานในคู่มือนี้สั่งผ่านแชต Antigravity ได้ ตารางด้านล่างมีคำสั่ง git หรือ gh ที่เทียบเท่า สำหรับอ่านกล่อง Allow ให้เข้าใจ",
        "foot": "คู่มือเสริม · GitHub และ Vercel", "src": SRC,
        "body": (
            b.sec("งานกับคำสั่งที่เทียบเท่า", b.table(["งาน", "พิมพ์ใน Antigravity (ตัวอย่าง)", "คำสั่งที่ AI รัน"], [
                ["ตรวจการเชื่อมบัญชี", "ตรวจว่า gh login บัญชีใดอยู่", "`gh auth status`"],
                ["สร้าง repo และส่งไฟล์ครั้งแรก", "สร้าง repo ชื่อ … แบบ Public แล้ว push", "`git init` · `git add .` · `git commit` · `gh repo create --source . --push`"],
                ["clone", "clone โปรเจกต์จาก URL … ลงในโฟลเดอร์นี้", "`git clone URL`"],
                ["รันในเครื่อง", "รันเว็บนี้ด้วย npx serve", "`npx serve` หรือ `npx.cmd serve`"],
                ["หยุดเว็บ", "หยุดเว็บเซิร์ฟเวอร์", "ปิดโปรเซสที่พอร์ต 3000"],
                ["ดูว่าแก้อะไรไป", "แสดง git diff", "`git status` · `git diff`"],
                ["ส่งงานที่แก้", "commit ด้วยข้อความ … แล้ว push", "`git add .` · `git commit -m` · `git push`"],
                ["ดึงงานล่าสุด", "pull งานล่าสุดจาก GitHub", "`git pull`"],
                ["login ด้วย token", "(พิมพ์เองใน Terminal)", "`gh auth login` → Paste an authentication token"]]))
            + '<div class="grid2">'
            + b.check(["`gh auth status` ขึ้นชื่อบัญชีของท่าน", "repo บน GitHub มีไฟล์ครบ และไม่มีไฟล์ลับ", "รันที่ `localhost:3000` แล้วข้อมูลขึ้นครบ",
                       "เว็บ `.vercel.app` เปิดได้จากมือถือ", "แก้ 1 จุด → push → เว็บจริงเปลี่ยนภายใน 2 นาที", "token ที่สร้างไว้ทดลอง ลบทิ้งหรือมีวันหมดอายุ"],
                      "รายการตรวจก่อนส่งงาน")
            + b.why(["แยก **แก้** กับ **commit/push** เป็น 2 คำสั่ง จะได้ตรวจที่ localhost ก่อนขึ้นเว็บจริง",
                     "ข้อความ commit สั้นและบอกว่าแก้อะไร ย้อนดูประวัติบน GitHub ได้ง่าย",
                     "อ่านคำสั่งในกล่อง Allow ทุกครั้ง โดยเฉพาะคำสั่งที่ลบไฟล์ หรือ `push --force`",
                     "ใช้ login ผ่านเบราว์เซอร์เป็นหลัก token ใช้เมื่อจำเป็นและตั้งวันหมดอายุเสมอ"], "หลักที่ควรจำ")
            + "</div>"
            + b.sec("ลำดับงานเมื่อเริ่มเว็บใหม่ครั้งต่อไป", b.flowrow([
                ("1", "`gh auth status` ตรวจบัญชี"), ("2", "สร้าง repo และ push ครั้งแรก"), ("3", "Vercel: Import → Deploy"),
                ("4", "แก้ → ตรวจที่ localhost"), ("5", "commit และ push"), ("6", "รอ 1 นาที ดูเว็บจริง")]))
            + b.sec("ที่อยู่ของตัวอย่างในคู่มือนี้", b.table(["สิ่งที่ได้", "ที่อยู่"], [
                ["repo บน GitHub", "https://github.com/babankbro/room-schedule-demo"],
                ["เว็บจริงบน Vercel", "https://room-schedule-demo.vercel.app"],
                ["commit แรก และ commit แก้หัวข้อ", "`331217f` เริ่มต้นโปรเจกต์ · `7798515` แก้หัวข้อหน้าเว็บ"]]))
        ),
    })
    return P

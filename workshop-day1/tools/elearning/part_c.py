"""Module 08: supplementary guide — GitHub repo, clone, run with node, gh login and token, Vercel, edit and push.

Same content as the 11-page PDF built by manual/build_guide.py. Every screenshot comes from a real run on
9 Dec 2569 (shots/guide, copied to /images/guide). The prompts are imported from manual/pages_guide.py so the
PDF and the website always show the same text.
"""
import sys
from pathlib import Path

from common import WS, img, q, logo, logo_strip

sys.path.insert(0, str(WS / "manual"))
from pages_guide import P_CLONE, P_CREATE, P_EDIT, P_PUSH, P_RUN, P_STOP  # noqa: E402

M, L, X = {}, {}, {}

PDF = "/api/content/downloads/guide-github-vercel.pdf"


def g(name: str, caption: str) -> str:
    return img(f"guide/{name}", caption)


def pr(text: str) -> str:
    return f"```prompt\n{text}\n```\n"


ALLOW = """> [!TIP]
> **กล่อง Allow** คือ Antigravity ขออนุญาตรันคำสั่งนอกพื้นที่ทดลอง อ่านคำสั่งในกล่องก่อนทุกครั้ง ถ้าตรงกับที่สั่ง เลือก **1 Yes, allow this time** แล้วกด **Submit** ถ้าไม่ใช่ เลือก **4 No** แล้วพิมพ์บอกสิ่งที่ต้องการ"""

# =============================================================== 08
M["08"] = f"""## วัตถุประสงค์การเรียนรู้

- สร้าง repo บน GitHub นำไฟล์เข้า และ clone ลงเครื่องได้ ทั้งสั่งผ่าน Antigravity และกดเองบนเว็บ
- รันเว็บในเครื่องด้วย `npx serve` และหยุดเว็บเมื่อใช้เสร็จ
- เชื่อม `gh` กับบัญชี GitHub ด้วยเบราว์เซอร์หรือ token อย่างปลอดภัย
- นำ repo ขึ้น Vercel แล้วแก้เว็บ push และเห็นเว็บจริงเปลี่ยนเอง

> [!NOTE]
> ทุกขั้นในบทนี้ทำจริงและถ่ายภาพเมื่อ 9 ธ.ค. 2569 กับ repo ตัวอย่าง `room-schedule-demo` (เว็บตารางห้องประชุมจากโจทย์ 2) ผลจริงอยู่ที่ https://github.com/babankbro/room-schedule-demo และ https://room-schedule-demo.vercel.app ผู้เรียนเปลี่ยนชื่อ repo และชื่อบัญชีเป็นของตนเอง เนื้อหาเดียวกันในรูปแบบพิมพ์ได้: [คู่มือเสริม PDF 11 หน้า]({PDF})

## 0. เส้นทางของเว็บหนึ่งเว็บ

{logo_strip([("git", "Git"), ("github", "GitHub"), ("antigravity", "Antigravity"), ("nodedotjs", "Node.js"), ("vercel", "Vercel")])}
```mermaid
flowchart LR
  A["โฟลเดอร์ในเครื่อง"] -- "หัวข้อ 1–2 push" --> B["repo บน GitHub"]
  B -- "หัวข้อ 3 clone" --> C["อีกเครื่องหนึ่ง"]
  C -- "หัวข้อ 4 npx serve" --> D["localhost:3000"]
  B -- "หัวข้อ 6 Import" --> E["เว็บจริง .vercel.app"]
  D -- "หัวข้อ 7 แก้แล้ว push" --> B
```

| คำ | ความหมาย |
|---|---|
| **repo** | โฟลเดอร์โปรเจกต์บน GitHub ที่เก็บประวัติการแก้ทุกครั้ง |
| **commit** | บันทึกสถานะไฟล์หนึ่งรุ่น พร้อมข้อความว่าแก้อะไร |
| **push** | ส่ง commit จากเครื่องขึ้น GitHub |
| **clone** | คัดลอก repo จาก GitHub ลงเครื่องพร้อมประวัติ |
| **gh** | GitHub CLI โปรแกรมที่ login บัญชี GitHub ให้ git และ Antigravity |
| **token** | รหัสสำหรับโปรแกรม ใช้แทนการ login ผ่านเบราว์เซอร์ |
| **deploy** | นำเว็บขึ้นเซิร์ฟเวอร์จริงให้ทุกคนเปิดได้ |
| **localhost** | เว็บที่รันอยู่ในเครื่องเรา เปิดได้เฉพาะเครื่องนี้ |

**สิ่งที่ต้องมีก่อนเริ่ม**

| เครื่องมือ | ตรวจด้วย |
|---|---|
| Git | `git --version` |
| Node.js | `node -v` |
| GitHub CLI | `gh --version` |
| บัญชี GitHub ที่ login gh แล้ว | `gh auth status` (หัวข้อ 5) |
| บัญชี Vercel | สมัครที่ vercel.com ด้วย **Continue with GitHub** |

ถ้า `gh auth status` บอกว่ายังไม่ได้ login ให้ทำหัวข้อ 5 ก่อน แล้วกลับมาเริ่มหัวข้อ 1

{ALLOW}

## 1. {logo("github", "GitHub")}สร้าง repo ใหม่บน GitHub

repo คือโฟลเดอร์โปรเจกต์ที่เก็บบน GitHub พร้อมประวัติการแก้ทุกครั้ง ใช้แบ่งปันงานและเป็นต้นทางให้ Vercel นำขึ้นเว็บ
ทาง A ให้ Antigravity สร้างด้วยคำสั่ง `gh repo create` ไม่ต้องสลับหน้าจอ ทาง B สร้างเองบนเว็บ GitHub ได้ผลเหมือนกัน

**ทาง A · ใน Antigravity** (คำสั่งเดียวทำหัวข้อ 1 และ 2 ให้พร้อมกัน)

1. เปิด Antigravity → **Open Folder** → เลือกโฟลเดอร์เว็บ (ตัวอย่าง `room-schedule-demo`)
2. คลิกช่องแชตด้านล่าง วางคำสั่งนี้ (เปลี่ยนชื่อ repo เป็นของท่าน) แล้วกด **Enter**
3. กล่อง **Allow** `gh auth status` ขึ้น → เลือก **1 Yes, allow this time** → **Submit**
4. กล่อง **Allow** `gh repo create … --push` ขึ้น → ทำแบบเดียวกัน
5. AI ตอบที่อยู่ repo → คลิกลิงก์เพื่อเปิดดูใน GitHub

{pr(P_CREATE)}
{g("g1b-allow-gh-status.png", "กดครั้งที่ 1: อนุญาต gh auth status ให้ AI ตรวจบัญชี")}
{g("g1c-allow-repo-create.png", "กดครั้งที่ 2: อนุญาต gh repo create สร้าง repo และ push")}
{g("g1d-repo-created.png", "ผล: ที่อยู่ repo, commit แรก 331217f และ git status สะอาด")}
**ทาง B · บนเว็บ GitHub**

1. เข้า github.com → ปุ่ม **+** มุมขวาบน → **New repository**
2. ช่อง **Repository name** พิมพ์ `room-schedule-demo`
3. เลือก **Public** และไม่ติ๊ก **Add a README** เพราะจะส่งไฟล์จากเครื่องเข้าไป
4. กด **Create repository** → คัดลอก URL ที่ลงท้าย `.git` ไปใช้ในหัวข้อ 2

| อาการ | วิธีแก้ |
|---|---|
| `gh` is not recognized | ยังไม่ได้ติดตั้ง GitHub CLI ติดตั้งแล้วปิดเปิด Antigravity ใหม่ |
| AI บอกว่า `not logged in` | ทำหัวข้อ 5 login gh ก่อน แล้วสั่งคำสั่งเดิมอีกครั้ง |
| `Name already exists on this account` | มี repo ชื่อนี้แล้ว เปลี่ยนชื่อในคำสั่ง เช่น `room-schedule-demo-2` |

## 2. นำไฟล์เข้า repo: add → commit → push

การส่งไฟล์ขึ้น GitHub มี 3 จังหวะ: `git add` เลือกไฟล์ `git commit` บันทึกเป็นรุ่นพร้อมข้อความ และ `git push` ส่งขึ้น GitHub
คำสั่งในหัวข้อ 1 ให้ AI ทำ 3 จังหวะนี้แล้ว หัวข้อนี้อธิบายว่า AI รันอะไร และวิธีส่งไฟล์รอบถัดไปเมื่อแก้งาน

```mermaid
flowchart LR
  A["แก้ไฟล์"] --> B["git add<br/>เลือกไฟล์"] --> C["git commit<br/>บันทึกรุ่น + ข้อความ"] --> D["git push<br/>ส่งขึ้น GitHub"]
```

คำสั่งเทียบเท่าที่ AI รันให้ (ครั้งแรก)

```powershell
git init
git add .
git commit -m "เริ่มต้นโปรเจกต์เว็บตารางห้องประชุม"
gh repo create room-schedule-demo --public --source . --push
```

ครั้งถัดไป เมื่อแก้ไฟล์แล้ว

```powershell
git add .
git commit -m "แก้หัวข้อหน้าเว็บ"
git push
```

**ส่งไฟล์รอบถัดไปด้วย Antigravity**

1. แก้ไฟล์ให้เสร็จ และตรวจในเครื่องก่อน (หัวข้อ 4)
2. พิมพ์ในแชต `commit ด้วยข้อความ "…" แล้ว push ขึ้น GitHub`
3. กล่อง **Allow** `git push` → **1 Yes, allow this time** → **Submit**
4. เปิดหน้า repo บน GitHub กด **F5** เห็นข้อความ commit ใหม่ด้านบน

{g("g2a-repo-files.png", "repo บน GitHub หลัง push ครั้งแรก: 6 ไฟล์ และข้อความ commit")}
**ทาง B · อัปโหลดผ่านเว็บ GitHub** เหมาะกับไฟล์ไม่กี่ไฟล์ ถ้ามีโฟลเดอร์ย่อยหรือแก้บ่อย ใช้ทาง A

1. เปิดหน้า repo → **Add file** → **Upload files**
2. ลากไฟล์ทั้งหมดจากโฟลเดอร์มาวาง
3. ช่อง **Commit changes** พิมพ์ข้อความสั้น ๆ → กด **Commit changes**

**ดูประวัติว่าแก้อะไรไปบ้าง**

1. หน้า repo บน GitHub → คลิก **Commits** (ไอคอนนาฬิกาเหนือรายการไฟล์)
2. คลิกข้อความ commit ที่ต้องการ บรรทัด**สีแดง**คือของเดิมที่ถูกลบ บรรทัด**สีเขียว**คือของใหม่
3. ในเครื่องสั่ง AI ว่า `แสดงประวัติ commit` หรือพิมพ์ `git log --oneline`

```text
7798515 แก้หัวข้อหน้าเว็บ
331217f เริ่มต้นโปรเจกต์เว็บตารางห้องประชุม
```

> [!WARNING]
> ห้าม push ไฟล์ลับ เช่น `.env` รหัสผ่าน หรือ token ให้ใส่ชื่อไฟล์เหล่านี้ใน `.gitignore` ก่อน commit ถ้า push ไปแล้ว การลบไฟล์ภายหลังไม่พอ ต้องเปลี่ยนรหัสนั้นทิ้ง

## 3. clone repo ลงเครื่อง

clone คือการคัดลอก repo จาก GitHub ลงเครื่องพร้อมประวัติทั้งหมด ใช้เมื่อเปลี่ยนเครื่อง หรือเริ่มงานจาก template ของผู้อื่น
โฟลเดอร์ที่ clone มา push กลับได้ทันที ถ้าบัญชีที่ login gh มีสิทธิ์ใน repo นั้น

1. เปิดหน้า repo บน GitHub → กดปุ่มสีเขียว **Code**
2. แท็บ **Local** → **HTTPS** → กดไอคอนคัดลอกท้าย URL
3. สร้างโฟลเดอร์ว่างใหม่ (ตัวอย่าง `clone-test`) → เปิดใน Antigravity ด้วย **Open Folder**
4. วางคำสั่งนี้ แทน URL ด้วยที่คัดลอกมา → **Enter**
5. กล่อง **Allow** `git clone` → **1 Yes, allow this time** → **Submit**
6. อ่านรายชื่อไฟล์และคำสั่งรันที่ AI ตอบ

{g("g3a-code-button.png", "ปุ่ม Code → HTTPS → ไอคอนคัดลอก URL")}
{pr(P_CLONE)}
{g("g3c-allow-clone.png", "กล่อง Allow สำหรับ git clone")}
{g("g3d-clone-reply.png", "ผล: ได้ 6 ไฟล์ และ AI บอกให้รันด้วย npx serve")}
คำสั่งเทียบเท่าใน Terminal

```powershell
git clone https://github.com/babankbro/room-schedule-demo.git
```

| อาการ | วิธีแก้ |
|---|---|
| ไฟล์ไปอยู่ในโฟลเดอร์ซ้อน `clone-test/room-schedule-demo` | ปกติของ `git clone` ถ้าต้องการให้ลงโฟลเดอร์ปัจจุบัน สั่งว่า clone ลงโฟลเดอร์นี้ หรือใช้ `git clone URL .` |
| `Repository not found` | URL ผิด หรือ repo เป็น Private และบัญชีที่ login ไม่มีสิทธิ์ |

## 4. {logo("nodedotjs", "Node.js")}รัน repo ด้วย node ผ่าน Antigravity

เว็บที่อ่านไฟล์ CSV ต้องเปิดผ่านเว็บเซิร์ฟเวอร์ ดับเบิลคลิก `index.html` ไม่ได้ เพราะเบราว์เซอร์กันการอ่านไฟล์จาก `file://`
Node.js มีคำสั่ง `npx serve` เปิดเว็บเซิร์ฟเวอร์ชั่วคราวที่ `http://localhost:3000` โดยไม่ต้องติดตั้งอะไรเพิ่มในโปรเจกต์

1. เปิดโฟลเดอร์ที่ clone มาใน Antigravity → วางคำสั่งนี้ → **Enter**
2. กล่อง **Allow** `npx --yes serve` → **1 Yes, allow this time** → **Submit**
3. ถ้าขึ้นกล่องซ้ำเป็น `npx.cmd` แปลว่า AI แก้ปัญหา PowerShell ให้เอง → อนุญาตอีกครั้ง
4. AI ตอบลิงก์ `http://localhost:3000` → คลิกลิงก์ หรือพิมพ์ในเบราว์เซอร์
5. ใช้เสร็จ พิมพ์ในแชต `{P_STOP}`

{pr(P_RUN)}
{g("g4a-allow-npx.png", "กล่อง Allow แรก: npx --yes serve")}
{g("g4c-allow-npx-cmd.png", "AI เปลี่ยนเป็น npx.cmd เมื่อ PowerShell บล็อก npx.ps1")}
{g("g4d-run-reply.png", "ผล: ที่อยู่ localhost และวิธีหยุดเว็บ 2 วิธี")}
{g("g4b-localhost.png", "เว็บที่ http://localhost:3000 อ่าน CSV ได้ครบ 40 รายการ")}
{g("g4e-stop-server.png", "สั่ง หยุดเว็บเซิร์ฟเวอร์ แล้ว AI ปิดพอร์ต 3000 ให้")}
| อาการ | วิธีแก้ |
|---|---|
| `npx.ps1 cannot be loaded` | PowerShell ห้ามรันสคริปต์ ใช้ `npx.cmd serve` แทน |
| `port 3000 is in use` | มีเว็บอื่นรันค้าง สั่งหยุดก่อน หรือใช้พอร์ตที่ serve เสนอ |

## 5. เชื่อม gh กับบัญชี GitHub และสร้าง token

gh (GitHub CLI) ทำให้ git และ Antigravity ใช้บัญชี GitHub ได้ เช่น สร้าง repo และ push โดยไม่ต้องกรอกรหัสทุกครั้ง
login ครั้งเดียวต่อเครื่อง วิธีเบราว์เซอร์ง่ายที่สุด ถ้าเปิดเบราว์เซอร์ไม่ได้หรือใช้เครื่องร่วมกัน ใช้ token

**ขั้นที่ 1 · ตรวจว่าเชื่อมแล้วหรือยัง**

1. เปิด **Windows PowerShell** หรือ Terminal ใน Antigravity
2. พิมพ์ `gh auth status` → **Enter**
3. เห็น **✓ Logged in to github.com account …** และ scope มี `repo` แปลว่าพร้อมใช้ ข้ามไปขั้นที่ 4

{g("g5a-gh-status.png", "เครื่องที่เชื่อมแล้ว: ชื่อบัญชี โปรโตคอล https และ scope gist, read:org, repo")}
**ขั้นที่ 2 · login ครั้งแรก (วิธีเบราว์เซอร์)**

1. พิมพ์ `gh auth login` → **Enter**
2. **Where do you use GitHub?** → เลือก **GitHub.com** ด้วยลูกศร → **Enter**
3. **preferred protocol** → **HTTPS**
4. **Authenticate Git with your GitHub credentials?** → **Y**
5. **How would you like to authenticate?** → **Login with a web browser**
6. จดรหัส 8 ตัวที่ขึ้นบนจอ (one-time code) → กด **Enter**
7. เบราว์เซอร์เปิดหน้า `github.com/login/device` → วางรหัส → **Continue**
8. กด **Authorize github** ยืนยันด้วยรหัสผ่านหรือ passkey ของท่านเอง
9. กลับ Terminal เห็น **✓ Logged in as …** แล้วตรวจซ้ำด้วย `gh auth status`

{g("g5b-gh-login.png", "คำถามแรกของ gh auth login")}
**ขั้นที่ 3 · สร้าง token (Personal access token แบบ classic)**

token มีสิทธิ์ตาม scope ที่ติ๊ก จึงเลือกเท่าที่ gh ต้องใช้ (`repo` `read:org` `gist`) ตั้งวันหมดอายุ และห้ามส่งต่อให้ใคร

1. github.com → รูปโปรไฟล์มุมขวาบน → **Settings**
2. เมนูซ้ายล่างสุด → **Developer settings**
3. **Personal access tokens** → **Tokens (classic)** → **Generate new token** → **Generate new token (classic)**
4. ช่อง **Note** ตั้งชื่อให้จำได้ เช่น `gh-workshop` · **Expiration** เลือก **7** หรือ **30 days**
5. ติ๊ก **repo** · **read:org** (อยู่ใต้ admin:org) · **gist** ไม่ต้องติ๊กอย่างอื่น
6. เลื่อนลงล่างสุด กด **Generate token**
7. กดไอคอนคัดลอก token ที่ขึ้นต้น `ghp_` ทันที GitHub แสดงครั้งเดียว
8. Terminal: `gh auth login` → GitHub.com → HTTPS → Y → **Paste an authentication token** → วาง → **Enter**
9. ตรวจด้วย `gh auth status` เห็นชื่อบัญชีและ scope ครบ

{g("g5c-token-form.png", "ฟอร์ม New personal access token (classic): ช่อง Note และ Expiration")}
{g("g5d-token-scopes.png", "ติ๊ก scope repo, read:org และ gist")}
{g("g5e-token-generate.png", "ปุ่ม Generate token ท้ายหน้า (ภาพนี้กรอกฟอร์มให้ดูเท่านั้น ไม่ได้กด Generate จริง)")}
อีกวิธี ส่ง token จากไฟล์ แล้วลบไฟล์ทิ้งทันทีหลังใช้

```powershell
gh auth login --with-token < token.txt
del token.txt
```

> [!WARNING]
> ห้ามวาง token ในแชต AI ในไฟล์โปรเจกต์ หรือ commit ขึ้น GitHub ถ้าหลุด ให้กด **Delete** ที่หน้า Tokens (classic) ทันที เครื่องที่ใช้ร่วมกัน เมื่อเสร็จงานให้พิมพ์ `gh auth logout`

**ขั้นที่ 4 · สั่ง push**

```powershell
gh auth setup-git
git push
```

ใน Antigravity พิมพ์ `push ขึ้น GitHub` แล้วอนุญาตกล่อง `git push` ได้ผลเหมือนกัน (ภาพในหัวข้อ 7)

| อาการ | วิธีแก้ |
|---|---|
| Antigravity รัน `gh auth login` แล้วค้าง | คำสั่งนี้ต้องตอบคำถาม ให้พิมพ์ใน Terminal เอง |
| push แล้ว `403` หรือ `Permission denied` | บัญชีที่ login ไม่มีสิทธิ์ใน repo ตรวจชื่อด้วย `gh auth status` |
| มีหลายบัญชี | `gh auth switch` เลือกบัญชีที่ใช้ |

## 6. {logo("vercel", "Vercel")}นำ repo ขึ้น Vercel เป็นเว็บจริง

Vercel นำ repo บน GitHub ขึ้นเป็นเว็บที่ทุกคนเปิดได้ ที่อยู่ `ชื่อโปรเจกต์.vercel.app` ฟรีในแผน Hobby
เมื่อเชื่อม repo แล้ว ทุกครั้งที่ push ขึ้นกิ่ง main Vercel จะ deploy ใหม่ให้เอง (หัวข้อ 7)

1. เข้า vercel.com → **Log In** → **Continue with GitHub** ใช้บัญชีเดียวกับ repo
2. หน้า Dashboard กด **Create New** มุมขวาบน → **Project** (หรือ **Import** ในกล่อง New repositories detected)
3. หน้า **Import Git Repository** กด **Import** ที่แถว `room-schedule-demo`
4. ไม่เห็น repo: กด **Adjust GitHub App Permissions** แล้วอนุญาต repo นั้น
5. หน้า **New Project** ตรวจ Project Name · Application Preset **Other** · Root Directory `./`
6. กด **Deploy** รอไม่กี่วินาที จนขึ้น **Deployed to Production**
7. กด **Visit** เปิดเว็บจริง คัดลอกที่อยู่ส่งให้ผู้อื่นได้

{g("g6a-vercel-create-new.png", "Dashboard: ปุ่ม Create New มุมขวาบน หรือ Import")}
{g("g6b-vercel-import-list.png", "กด Import ที่ repo ของงาน")}
{g("g6c-vercel-configure.png", "ตรวจค่าแล้วกด Deploy")}
{g("g6d-vercel-deployed.png", "Deployed to Production → กด Visit")}
{g("g6e-live-site.png", "เว็บจริงที่ https://room-schedule-demo.vercel.app")}
| อาการ | วิธีแก้ |
|---|---|
| เปิดเว็บแล้ว 404 | `index.html` ต้องอยู่ที่ Root Directory ถ้าอยู่ในโฟลเดอร์ย่อย ให้แก้ Root Directory |
| ข้อมูล CSV ไม่ขึ้น แต่ในเครื่องขึ้น | Vercel แยกตัวพิมพ์เล็กใหญ่ ชื่อไฟล์ในโค้ดต้องตรงกับชื่อไฟล์จริง |

## 7. แก้เว็บ → push → ดู Vercel เปลี่ยนเอง

เมื่อ repo เชื่อมกับ Vercel แล้ว งานประจำมีแค่ แก้ → ดูในเครื่อง → commit และ push ไม่ต้องกด Deploy เอง
สั่งแก้กับ commit แยกกัน 2 คำสั่ง เพื่อให้มีจังหวะตรวจผลที่ localhost ก่อนส่งขึ้นเว็บจริง

**คำสั่งที่ 1 · แก้เว็บ แล้วตรวจที่ localhost**

1. เปิด Antigravity ที่โฟลเดอร์ที่ clone มา และให้ `npx serve` รันอยู่ (หัวข้อ 4)
2. วางคำสั่งแก้ ต่อท้ายว่า **ยังไม่ต้อง commit** → **Enter**
3. อ่านคำตอบ: ไฟล์ใด บรรทัดใด กด **Review** ดูส่วนที่เปลี่ยนได้
4. รีเฟรช `http://localhost:3000` ด้วย **F5** ตรวจว่าหัวข้อเปลี่ยนตามที่สั่ง ถ้ายังไม่ถูก สั่งแก้ต่อจนพอใจ

{pr(P_EDIT)}
{g("g7b-edit-reply.png", "AI แก้ 2 บรรทัด (title และ h1) · 1 file changed +2 −2 · ยังไม่ commit")}
{g("g7-localhost-edited.jpg", "ที่ localhost หัวข้อเปลี่ยนแล้ว แต่เว็บจริงยังเป็นแบบเดิม")}
> [!TIP]
> คำว่า **ยังไม่ต้อง commit** ทำให้ AI แก้ไฟล์อย่างเดียว เราจึงตรวจก่อนได้ ถ้าไม่ใส่ AI บางครั้ง commit และ push ต่อเลย

**คำสั่งที่ 2 · commit และ push**

1. วางคำสั่งที่ 2 → **Enter**
2. กล่อง **Allow push commit to GitHub?** `git push` → **1 Yes, allow this time** → **Submit**
3. AI ตอบหมายเลข commit (`7798515`) และ `main -> origin/main`
4. รอประมาณ 1 นาที เปิด GitHub → repo → **Commits** เห็น ✓ 1/1 คือ Vercel deploy ผ่าน
5. เปิด `https://room-schedule-demo.vercel.app` กด **F5** หัวข้อเปลี่ยนแล้ว

{pr(P_PUSH)}
{g("g7d-allow-push.png", "กล่อง Allow สำหรับ git push")}
{g("g7e-push-reply.png", "ผล: commit 7798515 และ push 331217f..7798515")}
{g("g7f-github-commits.png", "หน้า Commits ของ repo: ✓ 1/1 ข้าง commit ใหม่ คือ Vercel deploy ผ่าน")}
{g("g7g-live-before-after.png", "เว็บจริงก่อนและหลัง push: Vercel deploy ใหม่เองโดยไม่ต้องกดอะไรใน Vercel")}
| อาการ | วิธีแก้ |
|---|---|
| เว็บจริงยังเป็นแบบเดิม | รอ 1–2 นาที แล้วกด **Ctrl+F5** เพื่อล้าง cache ของเบราว์เซอร์ |
| หน้า Commits ขึ้น ✗ สีแดง | Vercel build ไม่ผ่าน เปิด Vercel → โปรเจกต์ → **Deployments** อ่าน log แล้วคัดลอกข้อความ error ให้ AI แก้ |
| push แล้ว `rejected` (fetch first) | บน GitHub มี commit ใหม่กว่า สั่ง AI ให้ `git pull` ก่อน แล้ว push อีกครั้ง |

## สรุปคำสั่ง

ทุกงานในบทนี้สั่งผ่านแชต Antigravity ได้ ตารางนี้มีคำสั่ง git หรือ gh ที่เทียบเท่า สำหรับอ่านกล่อง Allow ให้เข้าใจ

| งาน | พิมพ์ใน Antigravity (ตัวอย่าง) | คำสั่งที่ AI รัน |
|---|---|---|
| ตรวจการเชื่อมบัญชี | ตรวจว่า gh login บัญชีใดอยู่ | `gh auth status` |
| สร้าง repo และส่งไฟล์ครั้งแรก | สร้าง repo ชื่อ … แบบ Public แล้ว push | `git init` · `git add .` · `git commit` · `gh repo create --source . --push` |
| clone | clone โปรเจกต์จาก URL … ลงในโฟลเดอร์นี้ | `git clone URL` |
| รันในเครื่อง | รันเว็บนี้ด้วย npx serve | `npx serve` หรือ `npx.cmd serve` |
| หยุดเว็บ | หยุดเว็บเซิร์ฟเวอร์ | ปิดโปรเซสที่พอร์ต 3000 |
| ดูว่าแก้อะไรไป | แสดง git diff | `git status` · `git diff` |
| ส่งงานที่แก้ | commit ด้วยข้อความ … แล้ว push | `git add .` · `git commit -m` · `git push` |
| ดึงงานล่าสุด | pull งานล่าสุดจาก GitHub | `git pull` |
| login ด้วย token | (พิมพ์เองใน Terminal) | `gh auth login` → Paste an authentication token |

## สรุป

- แยก **แก้** กับ **commit/push** เป็น 2 คำสั่ง จะได้ตรวจที่ localhost ก่อนขึ้นเว็บจริง
- ข้อความ commit สั้นและบอกว่าแก้อะไร ย้อนดูประวัติบน GitHub ได้ง่าย
- อ่านคำสั่งในกล่อง Allow ทุกครั้ง โดยเฉพาะคำสั่งที่ลบไฟล์ หรือ `push --force`
- ใช้ login ผ่านเบราว์เซอร์เป็นหลัก token ใช้เมื่อจำเป็นและตั้งวันหมดอายุเสมอ
"""

L["08"] = f"""## ข้อมูลทั่วไปของใบงาน

| รายการ | รายละเอียด |
|---|---|
| เวลา | 30 นาที |
| สิ่งที่ต้องมี | โฟลเดอร์เว็บที่รันได้ (เช่น เว็บโจทย์ 2) · Git · Node.js · GitHub CLI · บัญชี GitHub และ Vercel |
| ผลงาน | ลิงก์ repo และลิงก์ `vercel.app` ที่หัวข้อเปลี่ยนหลัง push |
| อ่านประกอบ | [บทที่ 08](/module/08) หรือ [คู่มือเสริม PDF 11 หน้า]({PDF}) |

{ALLOW}

## ขั้นที่ 1 · ตรวจบัญชี gh

```powershell
gh auth status
```

- [ ] ขึ้น **✓ Logged in to github.com account (ชื่อบัญชีของท่าน)** ถ้ายังไม่ได้ login ทำตามหัวข้อ 5 ในบทเรียน

## ขั้นที่ 2 · สร้าง repo และ push ครั้งแรก

เปิดโฟลเดอร์เว็บใน Antigravity แล้ววางคำสั่งนี้ (เปลี่ยนชื่อ repo และคำอธิบายโฟลเดอร์เป็นของท่าน) อนุญาตกล่อง Allow 2 ครั้ง

{pr(P_CREATE)}
- [ ] AI ตอบที่อยู่ repo และ `git status` สะอาด
- [ ] เปิด repo บน GitHub แล้วเห็นไฟล์ครบ และไม่มีไฟล์ลับ

## ขั้นที่ 3 · clone ลงโฟลเดอร์ใหม่

สร้างโฟลเดอร์ว่าง `clone-test` เปิดใน Antigravity แล้ววางคำสั่งนี้ (แทน URL ด้วย repo ของท่าน)

{pr(P_CLONE)}
- [ ] ได้ไฟล์ครบเหมือนบน GitHub

## ขั้นที่ 4 · รันด้วย node

{pr(P_RUN)}
- [ ] เปิด `http://localhost:3000` แล้วเว็บแสดงข้อมูลครบ

## ขั้นที่ 5 · Deploy ที่ Vercel

1. vercel.com → **Create New** → **Project**
2. **Import** ที่ repo ของท่าน → ตรวจ Root Directory → **Deploy**
3. กด **Visit**

- [ ] ลิงก์ `vercel.app` เปิดจากโทรศัพท์ได้

## ขั้นที่ 6 · แก้ ตรวจในเครื่อง แล้ว push

คำสั่งที่ 1 (เปลี่ยนข้อความหัวข้อเป็นของเว็บท่าน)

{pr(P_EDIT)}
- [ ] รีเฟรช `localhost:3000` แล้วหัวข้อเปลี่ยน แต่เว็บ `vercel.app` ยังเป็นแบบเดิม

คำสั่งที่ 2

{pr(P_PUSH)}
- [ ] หน้า Commits บน GitHub ขึ้น ✓ ข้าง commit ใหม่
- [ ] โหลดลิงก์ `vercel.app` ใหม่ภายใน 2 นาที หัวข้อเปลี่ยนเอง

## ขั้นที่ 7 · ปิดงาน

{pr(P_STOP)}
- [ ] พอร์ต 3000 ปิดแล้ว
- [ ] token ที่สร้างไว้ทดลอง ลบทิ้งแล้ว หรือมีวันหมดอายุ
- [ ] เครื่องที่ใช้ร่วมกัน พิมพ์ `gh auth logout` แล้ว

## จุดตรวจรวม

- [ ] ส่งลิงก์ repo และลิงก์ `vercel.app` ในกลุ่ม LINE
"""

X["08"] = [
    q(1, "ก่อนให้ Antigravity สร้าง repo ด้วย gh repo create ควรตรวจอะไรก่อน", ["ขนาดของโฟลเดอร์", "gh auth status ว่า login บัญชีที่ถูกต้องแล้ว", "รุ่นของเบราว์เซอร์", "จำนวนไฟล์ CSS"], "ข",
      "gh ใช้บัญชีที่ login ไว้สร้าง repo และ push ถ้ายังไม่ login หรือผิดบัญชี คำสั่งจะล้มหรือไปสร้างในบัญชีอื่น"),
    q(2, "กล่อง Allow ขึ้นคำสั่งที่ไม่ตรงกับที่สั่ง เช่น ลบโฟลเดอร์ ควรทำอย่างไร", ["เลือก 1 Yes เพื่อให้งานเสร็จเร็ว", "เลือก 4 No แล้วพิมพ์บอกสิ่งที่ต้องการ", "ปิด Antigravity ทันที", "เลือก Always allow"], "ข",
      "อ่านคำสั่งในกล่องทุกครั้ง อนุญาตเฉพาะคำสั่งที่ตรงกับงาน ถ้าไม่ใช่ให้ปฏิเสธแล้วบอก AI ใหม่"),
    q(3, "เหตุใดเว็บที่อ่านไฟล์ CSV ต้องรันด้วย npx serve แทนการดับเบิลคลิก index.html", ["เพราะ npx serve ทำให้เว็บสวยขึ้น", "เพราะเบราว์เซอร์กันการอ่านไฟล์จาก file:// เว็บต้องเปิดผ่านเว็บเซิร์ฟเวอร์", "เพราะ index.html ต้องแปลงเป็น PDF ก่อน", "เพราะ Vercel บังคับ"], "ข",
      "npx serve เปิดเว็บเซิร์ฟเวอร์ชั่วคราวที่ localhost:3000 ให้ JavaScript อ่าน CSV ได้"),
    q(4, "การสร้าง token ให้ gh ข้อใดถูกต้อง", ["ติ๊กทุก scope เผื่อใช้ภายหลัง", "ติ๊กเฉพาะ repo, read:org, gist และตั้งวันหมดอายุ", "วาง token ในแชต AI ให้ช่วย login", "commit token ไว้ใน repo กันลืม"], "ข",
      "ให้สิทธิ์เท่าที่จำเป็นและตั้งวันหมดอายุ token ห้ามวางในแชต ในไฟล์ หรือขึ้น GitHub ถ้าหลุดให้ลบทิ้งทันที"),
    q(5, "เชื่อม repo กับ Vercel แล้ว push การแก้ไขขึ้นกิ่ง main จะเกิดอะไรขึ้น", ["ต้องกด Deploy ใน Vercel เองทุกครั้ง", "Vercel build และเปลี่ยนเว็บจริงให้เองภายในประมาณ 1 นาที", "ต้องสร้างโปรเจกต์ Vercel ใหม่", "เว็บเดิมถูกลบ"], "ข",
      "ในการทดสอบจริง push commit 7798515 แล้ว Vercel deploy เอง หน้า Commits ขึ้น ✓ และหัวข้อบนเว็บจริงเปลี่ยนตาม"),
    q(6, "เหตุใดจึงแยกคำสั่ง แก้เว็บ (ยังไม่ต้อง commit) กับคำสั่ง commit และ push", ["เพื่อประหยัดโควตา AI", "เพื่อตรวจผลที่ localhost ก่อนส่งขึ้นเว็บจริง", "เพราะ git ห้าม commit ทันที", "เพราะ Vercel ต้องการ 2 commit"], "ข",
      "การแยก 2 คำสั่งให้มีจังหวะตรวจในเครื่อง ถ้าผิดก็สั่งแก้ต่อได้ก่อนที่ผู้ใช้จะเห็นบนเว็บจริง"),
]

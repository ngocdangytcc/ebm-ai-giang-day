# 02 — Nghiên cứu gốc và tổng quan (literature-scout)

Ngày tra: 2026-12-12. Người tra: teammate `literature-scout` (buổi thực hành đánh giá y văn, giảng dạy).
Mọi số liệu dưới đây lấy từ bài đã mở được (toàn văn PMC hoặc tóm tắt PubMed/Consensus); mục nào chỉ đọc tóm tắt đều ghi rõ. Tài liệu này không đưa ra y lệnh.

---

## 1. Ca lâm sàng và câu hỏi PICO

**Ca giả lập:** nam 56 tuổi, bệnh mạch vành (đặt stent sau nhồi máu cơ tim 2 năm trước) và đái tháo đường type 2; lần này nhập viện vì đau thắt ngực không ổn định, đã can thiệp, ổn định, dự kiến ra viện sau 2–3 ngày; Việt Nam.

**Câu hỏi chính (PICO)**

| Thành phần | Nội dung |
|---|---|
| P | Người ≥50 tuổi, ưu tiên có đái tháo đường type 2 và/hoặc bệnh mạch vành/bệnh tim mạch, kể cả sau hội chứng mạch vành cấp (HCMVC) |
| I | Vắc xin zona tái tổ hợp có tá chất (RZV; gE + AS01B; 2 liều cách 2–6 tháng) |
| C | Giả dược/không tiêm; hoặc vắc xin zona sống giảm độc lực (ZVL) nếu so sánh trực tiếp |
| O | Zona (HZ); đau dây thần kinh sau zona (PHN); biến cố tim mạch (nhồi máu cơ tim, đột quỵ, MACE); biến cố bất lợi nghiêm trọng (SAE); phản ứng tại chỗ/toàn thân; hội chứng Guillain-Barré (GBS) |

**Câu hỏi phụ về thời điểm:** có dữ liệu về tiêm RZV (hoặc tiêm vắc xin nói chung, ví dụ cúm trong thử nghiệm IAMI) ngay sau HCMVC hoặc trong lúc nằm viện không?

---

## 2. Chiến lược tìm kiếm (ghi nguyên văn)

### 2.1 PubMed (MCP PubMed `search_articles`; không dùng bộ lọc ngày/loại bài; sắp xếp theo relevance; ngày tra 2026-12-12)

| # | Chuỗi tìm kiếm (nguyên văn) | Tổng số kết quả PubMed | Số bản ghi đã lấy để sàng lọc |
|---|---|---|---|
| P1 | `recombinant zoster vaccine AND (diabetes OR cardiovascular OR coronary)` | 49 | 40 |
| P2 | `(herpes zoster vaccine OR zoster vaccination) AND (myocardial infarction OR stroke OR cardiovascular events)` | 153 | 40 |
| P3 | `herpes zoster AND (myocardial infarction OR stroke) AND (meta-analysis OR systematic review)` | 23 | 23 |
| P4 | `(ZOE-50 OR ZOE-70 OR "HZ/su") AND (efficacy OR long-term OR follow-up) AND zoster` | 50 | 40 |
| P5 | `(influenza vaccination) AND (myocardial infarction OR acute coronary syndrome) AND (randomized OR IAMI) AND (in-hospital OR early OR after)` | 58 | 30 |
| P6 | `recombinant zoster vaccine AND Guillain-Barre` | 19 | 19 |
| P7 | `recombinant zoster vaccine effectiveness AND (diabetes OR immunocompromised OR chronic conditions) AND (cohort OR Medicare)` | 39 | 30 |
| P8 | `zoster vaccine AND (acute coronary syndrome OR "after myocardial infarction" OR "recent myocardial infarction") AND (timing OR vaccination)` | **0** | 0 |
| P9 | `Cochrane Database Syst Rev[Journal] AND herpes zoster vaccine` | 9 | 9 |
| P10 | `herpes zoster vaccine effectiveness cardiovascular events meta-analysis Williams` (tra bài thấy trên Consensus) | 0 | 0 |
| P11 | `Kornelius herpes zoster vaccination cardiovascular diabetes BMJ Open` (tra PMID bài thấy trên Consensus) | 1 | 1 |
| P12 | `Lee S live zoster vaccination cardiovascular outcomes nationwide South Korean` (tra PMID bài thấy trên Consensus) | 3 | 3 |

Ghi chú kỹ thuật: với P1, P2, P4, P5, P7 chỉ lấy trang đầu (30–40 bản ghi theo relevance), không duyệt hết. P8 (vắc xin zona + HCMVC/thời điểm) trả về 0 kết quả.

### 2.2 Consensus (MCP Consensus `search`; không đặt bộ lọc nào)

| # | Câu truy vấn (nguyên văn) | page_size | Số kết quả trả về |
|---|---|---|---|
| C1 | `recombinant zoster vaccine benefits in older adults with diabetes and coronary heart disease: herpes zoster, postherpetic neuralgia, cardiovascular events and safety` | 25 | 25 |
| C2 | `timing of vaccination after acute coronary syndrome or myocardial infarction: in-hospital vaccination safety and cardiovascular outcomes (zoster or influenza vaccine)` | 20 | 20 |

Ghi chú kỹ thuật: gói đang dùng chỉ trả trang đầu (page 0), tối đa 300 bài/lượt; bản ghi gói hiện tại không kèm DOI, thiết kế nghiên cứu, cỡ mẫu (cần gói trả phí). Vì vậy PMID của bài từ Consensus phải tra lại trên PubMed (P10–P12).

### 2.3 Europe PMC (REST API qua WebFetch)

- URL truy vấn: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=("zoster vaccine" OR "zoster vaccination") AND (cardiovascular OR "myocardial infarction" OR stroke) AND (PUB_TYPE:"systematic-review" OR "meta-analysis")&format=json&pageSize=50&resultType=lite`
- hitCount = **448**; đã sàng lọc 50 bản ghi đầu (theo thứ tự trả về mặc định).
- Cochrane Library: không truy cập trực tiếp giao diện Cochrane; tổng quan Cochrane được tìm qua PubMed (P9): bản cập nhật hiện hành là CD008858.pub5 (PMID 37781954, 2023); hai bản cũ (PMID 31696946, 26937872) PubMed gắn nhãn "updated", đã bị thay thế.

---

## 3. Gộp trùng và PRISMA giản lược

Gộp theo PMID (bài Consensus được khớp PMID bằng tên bài/tra lại PubMed; 14 bản ghi Consensus chưa khớp được PMID, giữ riêng).

| Nguồn | Số bản ghi đã sàng lọc | Trùng với nguồn trước | Mới sau gộp |
|---|---|---|---|
| PubMed (P1–P12) | 235 | 23 trùng giữa các chuỗi PubMed | 212 PMID duy nhất |
| Consensus (C1 + C2) | 45 | 27 PMID trùng PubMed; 3 trùng giữa C1–C2 | 1 PMID mới (42748460) + 14 bản ghi chưa khớp PMID |
| Europe PMC (50 đầu/448) | 50 | 12 trùng PubMed (6 trong số đó cũng có trên Consensus) | 38 (gồm 2 preprint Research Square không có PMID) |
| **Tổng** | **330** | | **264 bản ghi duy nhất** |
| Đọc toàn văn hoặc tóm tắt chi tiết | | | ~30 |
| **Đã chọn** | | | **6 (S1–S6)** |

Kiểm bài rút bỏ: metadata PubMed của các bài đã lấy không có thông báo "retraction" ở bài nào trong S1–S6 hay danh mục bổ sung (chỉ có vài thông báo "correction" ở bài không chọn, ví dụ PMID 41180339, 33874742). Không loại bài nào vì rút bỏ.

Nguồn của từng bài đã chọn:

| ID | PMID | PubMed | Consensus | Europe PMC |
|---|---|---|---|---|
| S1 | 31216205 | P1 | C1 | – |
| S2 | 40630610 | P4 | C1 | – |
| S3 | 41160032 | P3 | – | – |
| S4 | 42649256 | P1 | C1, C2 | – |
| S5 | 34724025 | P6, P7 | – | – |
| S6 | 34459211 | P5 | C2 | – |

---

## 4. Các nghiên cứu đã chọn (S1–S6)

### S1 — Phân tích gộp hậu kiểm ZOE-50/70 theo bệnh nền (đái tháo đường, bệnh mạch vành)

- **Trích dẫn:** Oostvogels L, Heineman TC, Johnson RW, Levin MJ, McElhaney JE, Van den Steen P, et al. Medical conditions at enrollment do not impact efficacy and safety of the adjuvanted recombinant zoster vaccine: a pooled post-hoc analysis of two parallel randomized trials. *Hum Vaccin Immunother.* 2019;15(12):2865–2872.
- **PMID:** 31216205 · **DOI:** 10.1080/21645515.2019.1627818 · **URL:** https://pubmed.ncbi.nlm.nih.gov/31216205/ (PMC6930113)
- **Thiết kế:** phân tích hậu kiểm (post hoc), gộp hai RCT pha 3 mù quan sát viên, đối chứng giả dược (ZOE-50 NCT01165177; ZOE-70 NCT01165229), 18 nước.
- **Quần thể:** 30.977 người tham gia; nhóm mTVC 13.881 RZV / 14.035 giả dược; tuổi trung bình 68,5 ± 9,8; **đái tháo đường 16,9%** (2.350 RZV / 2.372 giả dược; không phân biệt type); **bệnh mạch vành 7,2–7,5%** (1.003 / 1.055); tăng huyết áp ~52%; rối loạn lipid máu ~33%. Người châu Á Đông 13,7% + gốc Nhật 4,1%. Loại trừ suy giảm miễn dịch, tuổi thọ dự kiến <4 năm.
- **Can thiệp/so sánh:** RZV 2 liều cách 2 tháng vs giả dược (nước muối).
- **Kết cục chính và định nghĩa:** HZ lần đầu = ban mới một bên kèm đau, không có chẩn đoán khác, xác nhận PCR hoặc hội đồng thẩm định; an toàn: SAE đến 12 tháng sau liều 2; tử vong và bệnh qua trung gian miễn dịch tiềm ẩn (pIMD) suốt nghiên cứu.
- **Theo dõi:** khoảng 3,7 năm/người (tính từ người-năm ÷ N trong phân nhóm; ZOE-50 trung bình 3,2 năm, ZOE-70 3,7 năm).
- **Số liệu chính (hiệu quả tương đối, % VE, CI 95%) và số tuyệt đối:**
  - **Bệnh mạch vành:** RZV 1/1.003 ca (0,3/1.000 người-năm) vs giả dược 35/1.055 (8,9/1.000 người-năm); **VE 97,0% (82,3–99,9)**.
  - **Đái tháo đường:** RZV 7/2.350 (0,8/1.000 người-năm) vs 80/2.372 (9,2/1.000 người-năm); **VE 91,2% (81,1–96,6)**.
  - ≥3 bệnh nền: VE 90,5% (84,8–94,4); ≥6 bệnh nền: 90,9% (62,5–99,0).
  - **NNT do literature-scout tự tính (không có trong bài):** (a) theo tỉ lệ dồn trong ~3,7 năm: bệnh mạch vành ARR = 35/1.055 − 1/1.003 = 3,22% → **NNT ≈ 32 người tiêm để tránh 1 ca zona trong ~3,7 năm**; đái tháo đường ARR = 80/2.372 − 7/2.350 = 3,07% → **NNT ≈ 33 trong ~3,6 năm**. (b) theo tỉ suất: chênh 8,6 và 8,4 ca/1.000 người-năm → NNT ≈ 116 và ≈ 119 **người-năm** (tức tiêm ~116–119 người để tránh 1 ca trong 1 năm, giả định tỉ suất hằng định). Đây là phân nhóm hậu kiểm, NNT chỉ mang tính minh họa.
- **Phân nhóm:** định nghĩa theo thuật ngữ MedDRA ghi nhận lúc tuyển (bệnh ≥500 người trong ZOE-70 + vài bệnh tăng nguy cơ HZ); **post hoc, không định trước, không hiệu chỉnh đa so sánh**.
- **An toàn (phân nhóm bệnh mạch vành):** SAE đến 1 năm sau liều 2: 20,4% (18,0–22,9) RZV vs 20,3% (18,0–22,8) giả dược; tử vong toàn giai đoạn 8,6% vs 9,3%; pIMD 1,0% vs 0,9%. **Đái tháo đường:** SAE 15,2% vs 15,4%; tử vong 7,3% vs 8,3%; pIMD 1,0% vs 1,3%. Không có tín hiệu an toàn theo loại/số bệnh nền.
- **Tài trợ/COI:** thử nghiệm ZOE thuộc chương trình GSK (bài dẫn sổ đăng ký nghiên cứu GSK 110390/113077; bài gốc NEJM ghi "Funded by GlaxoSmithKline Biologicals"). Phần khai báo COI của bài S1 không có trong bản toàn văn PMC trả về.
- **Mức đọc:** **TOÀN VĂN** (PMC).
- **Giới hạn đối với ca:** phân nhóm nhỏ, hậu kiểm; không phân biệt đái tháo đường type 1/2; không có thông tin mức độ bệnh mạch vành, không có người vừa bị HCMVC (thời điểm tiêm so với biến cố tim không được báo cáo); không có địa điểm Việt Nam; thiếu kết cục tim mạch như một hiệu quả của vắc xin.

### S2 — ZOE-LTFU: hiệu quả dài hạn đến 11 năm, kể cả PHN

- **Trích dẫn:** Strezova A, Díez Domingo J, Cunningham AL, Eto T, Andrews C, Arns C, et al. Final analysis of the ZOE-LTFU trial to 11 years post-vaccination: efficacy of the adjuvanted recombinant zoster vaccine against herpes zoster and related complications. *EClinicalMedicine.* 2025;83:103241.
- **PMID:** 40630610 · **DOI:** 10.1016/j.eclinm.2025.103241 · **URL:** https://pubmed.ncbi.nlm.nih.gov/40630610/ (PMC12235393)
- **Thiết kế:** nghiên cứu mở pha 3b theo dõi dài hạn người đã tiêm RZV trong ZOE-50/70 (NCT02723773); **không có nhóm giả dược đồng thời — dùng nhóm chứng lịch sử** dựng từ nhóm giả dược ZOE-50/70 (mô hình Poisson hiệu chỉnh vùng).
- **Quần thể:** mTVC 7.273 người; tuổi lúc tiêm 67,3 (SD 9,5); **đái tháo đường 17,9%**; **bệnh mạch vành 10,0%**; 84,5% có ≥1 bệnh nền; gốc Đông Á 14,9%; 18 nước/vùng (có Hàn Quốc, Đài Loan, Hồng Kông, Nhật; không có Việt Nam).
- **Can thiệp/so sánh:** RZV 2 liều (đã tiêm trong ZOE-50/70) vs chứng lịch sử.
- **Kết cục:** HZ lần đầu (định nghĩa như S1); PHN = đau "tệ nhất" ≥3 điểm trên thang ZBPI kéo dài/xuất hiện >90 ngày sau khởi phát ban; biến chứng khác (viêm mạch, lan tỏa, mắt, thần kinh, tạng, đột quỵ).
- **Theo dõi:** từ trung vị 5,6 đến 11,4 năm sau tiêm (ZOE-LTFU); tổng cộng từ 1 tháng sau liều 2 đến hết LTFU.
- **Số liệu chính:**
  - Trong giai đoạn LTFU, ≥50 tuổi: 69 ca HZ / 39.109 người-năm (1,8/1.000) vs dự kiến 341 ca (8,7/1.000); **VE 79,8% (73,7–84,6)**; 50–59 tuổi lúc tiêm: 86,7% (75,6–93,4); ≥70 tuổi: 73,2% (62,9–80,9).
  - Toàn bộ thời gian (từ 1 tháng sau liều 2 đến hết LTFU): **VE 87,7% (84,9–90,1)**; năm thứ 11: **82,0% (63,0–92,2)**.
  - **PHN trong LTFU:** 4 ca (0,1/1.000 người-năm) vs dự kiến 32 (0,8/1.000); **VE 87,5% (64,8–96,8)**; toàn bộ thời gian: 89,7% (78,7–95,7).
  - Biến chứng khác ngoài PHN: VE 91,7% (43,7–99,8) (1 vs 12 ca dự kiến).
  - Người có bệnh nền: tỉ suất HZ 1,2–2,7/1.000 người-năm tùy số bệnh nền (hậu kiểm, không tính VE).
- **Phân nhóm:** theo tuổi, giới, vùng (định trước là mục tiêu phụ); theo số bệnh nền: **hậu kiểm, chỉ mô tả tỉ suất**. Không có VE riêng cho đái tháo đường/bệnh mạch vành.
- **An toàn:** không có tử vong hay SAE được đánh giá là liên quan đến vắc xin trong suốt LTFU (nhóm không tiêm thêm).
- **Tài trợ/COI:** **GSK tài trợ và tham gia thiết kế, thu thập, phân tích, diễn giải số liệu, viết bài và quyết định nộp bài** (nguyên văn mục "Role of the funding source").
- **Mức đọc:** **TOÀN VĂN** (PMC).
- **Giới hạn đối với ca:** chứng lịch sử (nguy cơ sai lệch do thay đổi theo thời gian, kể cả giai đoạn COVID-19 năm 9–10); chỉ ~một nửa người tiêm ban đầu vào LTFU (nguy cơ chọn lọc); không có số liệu riêng cho người sau HCMVC; ca 56 tuổi thuộc nhóm 50–59 có VE cao nhất trong bài.

### S3 — Tổng quan hệ thống: zona và nguy cơ bệnh mạch vành/đột quỵ

- **Trích dẫn:** Kawai K, Muhere CF, Lemos EV, Francis JM. Viral Infections and Risk of Cardiovascular Disease: Systematic Review and Meta-Analysis. *J Am Heart Assoc.* 2025;14(21):e042670.
- **PMID:** 41160032 · **DOI:** 10.1161/JAHA.125.042670 · **URL:** https://pubmed.ncbi.nlm.nih.gov/41160032/ (PMC12684801)
- **Thiết kế:** tổng quan hệ thống + phân tích gộp nghiên cứu quan sát (cohort, bệnh–chứng, tự đối chứng SCCS); PROSPERO CRD42024564888; tìm đến 07/2024; mô hình hiệu ứng ngẫu nhiên.
- **Quần thể:** 155 nghiên cứu về nhiều virus; riêng zona: 20 nghiên cứu, gộp 18 (3 SCCS, 12 cohort, 3 bệnh–chứng). Bài không báo tỉ lệ đái tháo đường/bệnh tim mạch nền của người tham gia.
- **Phơi nhiễm/so sánh:** có zona vs không zona (hoặc giai đoạn nguy cơ vs giai đoạn chứng trong SCCS). **Không phải nghiên cứu về vắc xin.**
- **Kết cục:** CVD (tử vong tim mạch, đột quỵ, bệnh mạch vành), CHD, đột quỵ, suy tim.
- **Số liệu chính (zona):**
  - SCCS: đột quỵ tăng trong 3 tháng đầu sau zona — tuần 1–3: **IRR 1,61 (1,41–1,84)**; tuần 5–12: **IRR 1,24 (1,12–1,38)**.
  - Cohort: CVD **RR 1,31 (1,07–1,61)** (4 nghiên cứu); CHD **RR 1,12 (1,08–1,15)** (6 nghiên cứu); đột quỵ **RR 1,18 (1,09–1,27)** (10 nghiên cứu); vẫn tăng ở nghiên cứu theo dõi ≥5 năm.
  - Đều là **nguy cơ tương đối**; bài không báo số tuyệt đối.
- **Phân nhóm:** theo thời gian theo dõi (<5 vs ≥5 năm) và mức hiệu chỉnh nhiễu — định trước trong phương pháp.
- **Tài trợ/COI:** "Sources of Funding: None"; "Disclosures: None".
- **Mức đọc:** **TOÀN VĂN** (PMC); bảng/hình phụ lục (Figure S11–S15) không mở.
- **Giới hạn đối với ca:** dữ liệu quan sát, dị biệt cao; không tách người đã có bệnh mạch vành/đái tháo đường; nghiên cứu chủ yếu Bắc Mỹ, châu Âu, Đông Á; chỉ cho thấy zona làm tăng nguy cơ, **không** chứng minh tiêm vắc xin làm giảm biến cố tim mạch.

### S4 — RZV và biến cố tim mạch: "thí nghiệm tự nhiên" chuyển ZVL → RZV ở Mỹ

- **Trích dẫn:** Corsi-Zuelli F, Li F, Upthegrove R, Todd JA, Raman B, Harrison PJ, Taquet M. Recombinant shingles vaccination and the risk of cardiovascular events. *Nat Med.* 2026;32(10):3612–3616.
- **PMID:** 42649256 · **DOI:** 10.1038/s41591-026-04606-0 · **URL:** https://pubmed.ncbi.nlm.nih.gov/42649256/ (PMC13668725)
- **Thiết kế:** nghiên cứu quan sát dạng thí nghiệm tự nhiên (khung biến công cụ: thời điểm tiêm quyết định loại vắc xin) trên hồ sơ bệnh án điện tử TriNetX (~60 cơ sở y tế Mỹ); ghép cặp điểm xu hướng 1:1 theo 83 biến (có đái tháo đường, bệnh tim mạch, thuốc tim mạch).
- **Quần thể:** người ≥60 tuổi tiêm liều zona đầu tiên 04–09/2018 (93,5% nhận RZV) **vs** 04–09/2017 (98,6% nhận ZVL); 36.460 người mỗi nhóm sau ghép cặp. Loại trừ ung thư huyết học, suy giảm miễn dịch, thuốc ức chế miễn dịch. Tỉ lệ đái tháo đường/bệnh mạch vành chỉ có trong Supplementary Table 1 (chưa mở).
- **Can thiệp/so sánh:** RZV vs **ZVL** (không so với "không tiêm"; giả định ZVL không tác động tim mạch).
- **Kết cục chính:** tổ hợp bệnh tim thiếu máu cục bộ (I20–I25), đột quỵ thiếu máu (I63), suy tim (I50) theo mã ICD-10 chẩn đoán; theo dõi 1 ngày–7 năm; thước đo **RMTL ratio** (tỉ số thời gian trung bình "mất" do đã mắc kết cục).
- **Số liệu chính (tương đối):**
  - Tổ hợp tim mạch: **RMTL ratio 0,91 (0,88–0,95)** (≈9% giảm "gánh nặng"); E-value 1,42.
  - Bệnh tim thiếu máu cục bộ: 0,90 (0,87–0,94); suy tim: 0,88 (0,83–0,93); đột quỵ thiếu máu: 0,95 (0,87–1,03) (có ý nghĩa chỉ ở nam: 0,88 [0,78–0,98]); rung nhĩ: 0,93 (0,88–0,98); STEMI: 0,88 (0,75–1,04) (không ý nghĩa).
  - Đối chứng dương zona: 0,73 (0,65–0,82); đối chứng âm: 1,07 (0,97–1,17); xu hướng thời gian (TDaP 2017 vs 2018): 1,01 (0,99–1,03).
  - **Số tuyệt đối:** bài chỉ nêu chênh lệch tích lũy khoảng **0,8%** cho bệnh tim thiếu máu cục bộ + suy tim (và ~1,5% giảm IHD ở giữa thời gian theo dõi theo hình); không đủ dữ liệu để tính NNT có CI — **không tính NNT**.
  - Hiệu ứng tập trung ở 3,5 năm đầu, giảm dần nửa sau.
- **Phân nhóm:** theo giới (định trước; kiểm định hoán vị P = 0,53). Không có phân nhóm đái tháo đường hay bệnh mạch vành trong bản đã đọc.
- **An toàn:** không đánh giá biến cố bất lợi của vắc xin.
- **Tài trợ/COI:** bản PMC trả về không chứa mục tài trợ/khai báo lợi ích (bài ghi các mục này nằm ở bản online của tạp chí) — **chưa xác minh**. Tác giả thuộc ĐH Oxford.
- **Mức đọc:** **TOÀN VĂN** (PMC; chưa mở bảng phụ lục).
- **Giới hạn đối với ca:** quan sát, có thể còn nhiễu không đo (tác giả nêu rõ: không suy ra nhân quả); so với ZVL chứ không với không tiêm; người ≥60 tuổi (ca 56 tuổi); không có người vừa bị HCMVC; không có dữ liệu châu Á/Việt Nam; không đánh giá số liều.

### S5 — An toàn sau cấp phép: Guillain-Barré sau RZV (Medicare)

- **Trích dẫn:** Goud R, Lufkin B, Duffy J, Whitaker B, Wong HL, Liao J, et al. Risk of Guillain-Barré Syndrome Following Recombinant Zoster Vaccine in Medicare Beneficiaries. *JAMA Intern Med.* 2021;181(12):1623–1630.
- **PMID:** 34724025 · **DOI:** 10.1001/jamainternmed.2021.6227 · **URL:** https://pubmed.ncbi.nlm.nih.gov/34724025/ (PMC8561433 — PMC không cấp toàn văn XML)
- **Thiết kế:** cohort so sánh RZV vs ZVL + chuỗi ca tự đối chứng (SCCS) dựa trên dữ liệu bảo hiểm Medicare, xác nhận ca bằng hồ sơ bệnh án theo tiêu chuẩn Brighton.
- **Quần thể:** 849.397 người tiêm RZV và 1.817.099 người tiêm ZVL, ≥65 tuổi (RZV: tuổi trung bình 74,8; 58% nữ); SCCS trên 2.113.758 người tiêm RZV (10/2017–02/2020). Không báo tỉ lệ đái tháo đường/bệnh tim mạch trong tóm tắt.
- **Kết cục:** GBS trong cửa sổ nguy cơ ngày 1–42 vs cửa sổ chứng ngày 43–183.
- **Số liệu chính:**
  - Cohort RZV vs ZVL: **RR 2,34 (1,01–5,41)**.
  - SCCS (dữ liệu bảo hiểm): 24 ca trong cửa sổ nguy cơ vs 20 ca cửa sổ chứng; **RR 2,84 (1,53–5,27)**; **nguy cơ quy thuộc ≈ 3 ca/1 triệu liều (0,62–5,64)**.
  - SCCS xác nhận bằng hồ sơ: RR 4,96 (1,43–17,27).
  - Tác giả kết luận cân bằng lợi–hại vẫn nghiêng về tiêm.
- **Phân nhóm:** không có trong tóm tắt.
- **Tài trợ/COI:** không xem được trong bản đã mở.
- **Mức đọc:** **CHỈ TÓM TẮT** (kèm Key Points).
- **Giới hạn đối với ca:** người ≥65 tuổi Mỹ; GBS là biến cố rất hiếm nên chỉ đánh giá được ở quy mô dân số; không có dữ liệu châu Á.

### S6 — (Gián tiếp) Tiêm vắc xin cúm ngay sau nhồi máu cơ tim, trong lúc nằm viện: thử nghiệm IAMI

> Nhãn: **GIÁN TIẾP** — vắc xin cúm bất hoạt, không phải RZV. Dùng chỉ để trả lời câu hỏi phụ "tiêm vắc xin trong đợt nằm viện vì HCMVC có an toàn/khả thi không".

- **Trích dẫn:** Fröbert O, Götberg M, Erlinge D, Akhtar Z, Christiansen EH, MacIntyre CR, et al. Influenza Vaccination After Myocardial Infarction: A Randomized, Double-Blind, Placebo-Controlled, Multicenter Trial. *Circulation.* 2021;144(18):1476–1484.
- **PMID:** 34459211 · **DOI:** 10.1161/CIRCULATIONAHA.121.057042 · **URL:** https://pubmed.ncbi.nlm.nih.gov/34459211/
- **Thiết kế:** RCT mù đôi, đối chứng giả dược, đa trung tâm (30 trung tâm, 8 nước), do nghiên cứu viên khởi xướng (NCT02831608); dừng sớm vì COVID-19 trước khi đủ cỡ mẫu.
- **Quần thể:** 2.571 người được phân ngẫu nhiên (mITT 2.532); 99,7% vừa nhồi máu cơ tim, 0,3% bệnh mạch vành ổn định nguy cơ cao. Tỉ lệ đái tháo đường không có trong tóm tắt.
- **Can thiệp/so sánh:** vắc xin cúm bất hoạt vs nước muối, tiêm "ngay sau nhồi máu cơ tim" — theo bài phụ của chính thử nghiệm (Akhtar 2023, PMID 37925315) là **trong đợt nằm viện đầu tiên**.
- **Kết cục chính:** tổ hợp tử vong mọi nguyên nhân, nhồi máu cơ tim, huyết khối stent tại 12 tháng.
- **Số liệu chính:**
  - Kết cục chính: 67/1.272 (5,3%) vs 91/1.260 (7,2%); **HR 0,72 (0,52–0,99)**.
  - Tử vong mọi nguyên nhân 2,9% vs 4,9%, HR 0,59 (0,39–0,89); tử vong tim mạch 2,7% vs 4,5%, HR 0,59 (0,39–0,90); nhồi máu cơ tim 2,0% vs 2,4%, HR 0,86 (0,50–1,46).
  - **NNT tự tính:** ARR = 7,22% − 5,27% = 1,95% → **NNT ≈ 52 người tiêm để tránh 1 biến cố tổ hợp trong 12 tháng** (vắc xin cúm).
  - Bài phụ thời điểm (Akhtar 2023, PMID 37925315, hậu kiểm, chỉ tóm tắt): tiêm đầu mùa HR 0,69 (0,45–1,07) vs cuối mùa HR 0,74 (0,47–1,18); P tương tác 0,848 — không đủ bằng chứng khác biệt theo thời điểm trong mùa.
- **An toàn:** tóm tắt chính không nêu chi tiết; một tổng quan thấy trên Consensus (Maniar 2022, chỉ tóm tắt, chưa tra PMID) mô tả "không tăng biến cố bất lợi nghiêm trọng" — **chưa kiểm trên toàn văn IAMI**.
- **Tài trợ/COI:** "investigator-initiated" (tóm tắt); chi tiết nhà tài trợ chưa xem.
- **Mức đọc:** **CHỈ TÓM TẮT** (không có bản PMC).
- **Giới hạn đối với ca:** khác vắc xin (cúm bất hoạt, 1 liều, không tá chất AS01B); dừng sớm; khác bối cảnh (ca hiện tại là đau thắt ngực không ổn định, không phải nhồi máu cơ tim cấp — chưa rõ có tương đương). **Không suy diễn hiệu quả tim mạch hay độ an toàn của RZV khi tiêm trong đợt nằm viện từ thử nghiệm này.**

---

## 5. Kết luận về câu hỏi thời điểm (từ phía tìm kiếm)

- **Không tìm thấy** nghiên cứu nào (RCT hay quan sát) về tiêm **RZV** ngay sau HCMVC hoặc trong đợt nằm viện vì HCMVC: PubMed P8 = 0 kết quả; Consensus C2 không trả về bài RZV nào về thời điểm sau HCMVC; 50 bản ghi đầu Europe PMC không có.
- Bằng chứng **gián tiếp** chỉ có cho vắc xin cúm: IAMI (S6) tiêm trong đợt nằm viện sau nhồi máu cơ tim; VIP-ACS (bổ sung bên dưới) so liều kép trước ra viện với liều chuẩn 30 ngày sau — không khác biệt kết cục.
- Đồng thuận ESC 2025 về "vắc xin như một hình thức dự phòng tim mạch" (PMID 40582710) có bàn về thời điểm tiêm, nhưng **chỉ đọc tóm tắt**; nội dung khuyến cáo cụ thể thuộc phạm vi `guideline-scout`.

---

## 6. Bài bổ sung đã thấy, không chọn (kèm lý do)

| PMID / nguồn | Bài | Số liệu chính (đã thấy) | Mức đọc | Lý do không chọn |
|---|---|---|---|---|
| 25916341 | Lal H et al. ZOE-50, *NEJM* 2015;372:2087–96 | VE 97,2% (93,7–99,0); 6 vs 210 ca (0,3 vs 9,1/1.000 người-năm); phản ứng độ 3: 17,0% vs 3,2%; GSK tài trợ | Tóm tắt | Thử nghiệm gốc; S1/S2 đã dùng dữ liệu ZOE và sát ca hơn |
| 27626517 | Cunningham AL et al. ZOE-70, *NEJM* 2016;375:1019–32 | VE 89,8%; gộp ≥70 tuổi: HZ 91,3% (86,8–94,5), PHN 88,8% (68,7–97,1); phản ứng tại chỗ/toàn thân trong 7 ngày 79,0% vs 29,5%; GSK tài trợ | Tóm tắt | Như trên; ca 56 tuổi |
| 37781954 | de Oliveira Gomes J et al. Cochrane CD008858.pub5, 2023 | RZV vs giả dược: HZ RR 0,08 (0,03–0,23), NNTB 33 (~3,2 năm); SAE RR 0,97 (0,91–1,03); tử vong RR 0,94 (0,84–1,04); triệu chứng toàn thân RR 2,23 (NNTH 3,0); tại chỗ RR 6,89 (NNTH 1,5); chắc chắn vừa | Tóm tắt | Dân số khỏe mạnh, không tách bệnh nền; nên dùng làm nguồn số liệu phản ứng tại chỗ/toàn thân |
| 42308980 | Mbinta JF et al. *Vaccine* 2026;88:128842 (SR/MA quan sát) | VE thực tế RZV: miễn dịch bình thường 80,0% (74,1–84,5); **đái tháo đường 66,6% (41,8–80,9)**; sau 4 năm 73,0%; PHN 84,7% (60,9–94,0); dị biệt cao | Tóm tắt | Thay thế được S1 cho câu hỏi đời thực ở đái tháo đường; giới hạn 6 bài |
| 33606577 | Kim JH et al. *Hum Vaccin Immunother* 2021 (người châu Á trong ZOE) | ≥50 tuổi: VE 95,6% (86,4–99,1) HZ, 100% (35,4–100) PHN; ≥70 tuổi: 94,7% | Tóm tắt | Dữ liệu châu Á (không có Việt Nam), không tách bệnh nền; hậu kiểm; GSK |
| 38838170 | Thử nghiệm pha 4 ở Trung Quốc ≥50 tuổi, *Hum Vaccin Immunother* 2024 | 0 vs 31 ca; VE 100% (89,8–100); đau tại chỗ 72,1% vs 9,2%; mệt 43,4% vs 5,3% | Tóm tắt | Dữ liệu châu Á hữu ích cho phản ứng; theo dõi 15 tháng |
| 41860309 | Maniya MT et al. *Cardiol Rev* 2026 (SR/MA 9 nghiên cứu) | Tiêm vắc xin zona: đột quỵ OR 0,79 (0,70–0,89); NMCT OR 0,76 (0,65–0,89); MACE OR 0,77 (0,64–0,92); tử vong OR 0,56 (0,53–0,58); suy tim OR 0,81 (0,58–1,14) | Tóm tắt | Không rõ tỉ lệ RZV/ZVL trong tóm tắt; nghiên cứu quan sát; OR tử vong 0,56 gợi ý thiên lệch "người tiêm khỏe"; không có toàn văn |
| 39965942 | Kornelius E et al. *BMJ Open* 2025 (TriNetX, đái tháo đường) | Tiêm vắc xin zona (RZV hoặc ZVL): MACE HR 0,76 (0,72–0,79); CAD 0,73; đột quỵ 0,79; tử vong 0,54 (0,52–0,57) | Tóm tắt | Gộp RZV và ZVL; loại người có tiền sử MACE (không khớp ca có bệnh mạch vành); so với không tiêm — nhiễu "người tiêm khỏe" |
| 40795767 | Rayens E et al. *Clin Infect Dis* 2025 (KPSC) | 2 liều RZV vs không tiêm: NMCT nằm viện aHR 0,720 (0,588–0,881); đột quỵ nằm viện 0,575 (0,533–0,619) | Tóm tắt | Cohort so với không tiêm; S4 có thiết kế ít nhiễu hơn |
| 40324473 | Lee S et al. *Eur Heart J* 2025 (Hàn Quốc) | **ZVL** vs không tiêm: biến cố tim mạch HR 0,77 (0,76–0,78); MACE 0,74 | Tóm tắt | Vắc xin sống (ZVL), không phải RZV |
| 37340183 | Silverii GA et al. *Acta Diabetol* 2023 (SR/MA đái tháo đường) | RZV (2 RCT): OR HZ 0,09 (0,04–0,19), không khác SAE/tử vong; ZVL (3 quan sát): OR 0,51 | Tóm tắt | Phần RZV dựa trên cùng dữ liệu ZOE như S1 |
| 39901936 | Shu Y et al. *Prev Med Rep* 2025 (VAERS 10/2017–04/2024) | 66.849 báo cáo RZV, 97,3% không nghiêm trọng; hay gặp: phản ứng chỗ tiêm, sốt, ớn lạnh, đau đầu, mệt; 86 báo cáo tử vong | Tóm tắt | Báo cáo thụ động, không có mẫu số; S5 có thiết kế tốt hơn cho GBS |
| 37925315 | Akhtar Z et al. *Vaccine* 2023 (IAMI, thời điểm) | Đã dẫn trong S6 | Tóm tắt | Gộp vào S6 |
| 38154990 | VIP-ACS 45 ngày, *Vaccine* 2024 | Liều kép trong viện vs liều chuẩn ngày 30: WR 1,03 (0,70–1,53); không SAE | Tóm tắt (qua Consensus) | Vắc xin cúm; gián tiếp |
| Consensus C2, chưa tra PMID | Fonseca HAR et al. VIP-ACS, *Eur Heart J* 2022 | 1.801 người sau HCMVC; liều kép trước ra viện vs liều chuẩn ngoại trú 30 ngày: WR 1,02 (0,79–1,32); biến cố bất lợi ít, không khác | Tóm tắt | Vắc xin cúm; gián tiếp |
| 35486404 | Behrouzi B et al. *JAMA Netw Open* 2022 (MA 6 RCT cúm) | MACE RR 0,66 (0,53–0,83); HCMVC gần đây RR 0,55 (0,41–0,75) vs không HCMVC RR 1,00 | Tóm tắt (qua Consensus) | Vắc xin cúm; gián tiếp |
| 40582710 | Heidecker B et al. Đồng thuận ESC, *Eur Heart J* 2025 | Có lời khuyên thực hành về thời điểm tiêm | Tóm tắt | Là khuyến cáo — để `guideline-scout` |
| 28749981; 37219811 | SR/MA zona và biến cố tim/não, *PLoS One* 2017; SR/MA đột quỵ sau VZV, *J Neurovirol* 2023 | Zona tăng nguy cơ biến cố tim/não; đột quỵ RR 1,80 (1,42–2,29) trong 14 ngày, giảm dần theo thời gian (37219811) | Tóm tắt | S3 mới hơn, đầy đủ hơn |
| Consensus C1, không thấy trên PubMed (P10 = 0) | Williams C et al. *Eur Heart J* 2025 — SR/MA hiệu quả vắc xin zona với biến cố tim mạch | Chưa lấy số liệu | Chỉ tiêu đề | Có thể là tóm tắt hội nghị; không có PMID |
| 34283213, 36299530 | Các phân tích giữa kỳ ZOE-LTFU | — | Tiêu đề | Đã có bản cuối (S2) |

---

## 7. Giới hạn tìm kiếm

1. Chỉ một người sàng lọc, không sàng lọc độc lập kép; không đánh giá nguy cơ sai lệch bằng công cụ chuẩn (RoB 2, ROBINS-I) — để `evidence-auditor`.
2. Với các chuỗi PubMed có nhiều kết quả (P2: 153; P1, P4, P5, P7) chỉ sàng lọc 30–40 bản ghi đầu theo relevance; Europe PMC chỉ 50/448 bản ghi đầu. Có thể sót bài.
3. Consensus (gói hiện tại) chỉ trả trang đầu và không kèm DOI/thiết kế; 14 bản ghi Consensus chưa khớp được PMID; một số bài (Williams 2025 EHJ, VIP-ACS 2022) chỉ biết qua Consensus.
4. Không truy cập trực tiếp giao diện Cochrane Library hay Embase; Cochrane chỉ qua PubMed.
5. S5 (Goud 2021) và S6 (IAMI) chỉ đọc tóm tắt (PMC không cấp toàn văn / không có bản PMC). S4 chưa mở bảng phụ lục (tỉ lệ đái tháo đường, bệnh tim mạch, tài trợ). Phần khai báo tài trợ/COI của S1, S4, S5 không có trong bản đã mở.
6. Không có nghiên cứu nào tại Việt Nam; dữ liệu châu Á chỉ từ phân nhóm hậu kiểm ZOE và một thử nghiệm ở Trung Quốc.
7. Không có dữ liệu RZV ở người vừa bị HCMVC; dữ liệu tim mạch của RZV đều là quan sát (chưa có RCT với kết cục tim mạch).
8. Nhiều bài 2026 mới (S4, Maniya 2026, Mbinta 2026) chưa được thẩm định thêm bởi các nhóm độc lập.
9. Hiện chỉ có một RZV trên thị trường (do GSK sản xuất); các RCT hiệu quả (S1, S2, ZOE-50/70) đều do GSK tài trợ.

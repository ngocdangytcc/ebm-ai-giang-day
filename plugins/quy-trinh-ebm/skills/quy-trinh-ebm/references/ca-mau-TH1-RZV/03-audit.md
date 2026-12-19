# 03 — Bảng kiểm chứng bằng chứng (evidence-auditor)

- **Vai trò:** evidence-auditor. Mở lại nguồn gốc cho từng nhận định trong `01-guidelines.md` (G1–G23) và `02-studies.md` (S1–S6, bài bổ sung). Kiểm PMID ↔ tên bài ↔ tạp chí ↔ năm, rồi đối chiếu từng con số với bảng hoặc mục cụ thể.
- **Ngày kiểm:** 12/12/2026.
- **Đầu vào:** 01 và 02 được giữ nguyên, không sửa. Lỗi tìm thấy ghi ở mục 5.
- **Ca:** nam 56 tuổi, có bệnh mạch vành (đặt stent sau NMCT cách đây 2 năm) và ĐTĐ típ 2. Lần này nhập viện vì đau thắt ngực không ổn định, đã can thiệp, đang ổn định, dự kiến ra viện sau 2–3 ngày. Bối cảnh Việt Nam.
- **Phạm vi:** đây là tài liệu thực hành đánh giá y văn, **không phải y lệnh**. Quyết định tiêm và thời điểm tiêm thuộc về thầy thuốc điều trị.
- **Cách kiểm:**
  - Lấy metadata PubMed của 26 PMID; tất cả khớp tên bài, tạp chí và năm.
  - Đọc toàn văn PMC của S1–S4. Đọc tóm tắt của S5, S6 và bài bổ sung.
  - Mở trực tiếp các trang CDC/MMWR. Trích PDF bằng `pdftotext` cho nhãn FDA (Revised 2/2026), WHO WER 2025 và STIKO Epid Bull 45/2025.
  - Đọc ESC ACS 2023 và đồng thuận ESC 2025 qua bản toàn văn. Đọc ADA 2026 trên PMC.
  - Văn bản Việt Nam: đọc qua caselaw/vnras/hoatieu. Báo chí: mở từng bài.
  - Tra ClinicalTrials.gov để biết thử nghiệm RZV có kết cục tim mạch.
  - Tự tính lại mọi NNT từ số gốc.
- **Ký hiệu mức truy cập:**
  - **TV**: toàn văn (PMC hoặc PDF gốc).
  - **TV-WF**: toàn văn trang web gốc, mở bằng WebFetch.
  - **AB**: chỉ tóm tắt.
  - **TC**: trang thứ cấp, gồm báo, trang bệnh viện hay bài tóm tắt của hội.
  - **KM**: không mở được.
- **Ký hiệu khác:**
  - HCMVC: hội chứng mạch vành cấp.
  - MD: miễn dịch.
  - VE: hiệu quả vắc xin (tương đối).
  - KTC: khoảng tin cậy 95%.
  - py: người-năm.
  - NS: không có ý nghĩa thống kê.

---

## 1. Bảng kiểm chứng chính

| ID | Nhận định | Nguồn | Vị trí đối chiếu | Mức truy cập | GIỮ/SỬA/LOẠI | Câu đã sửa | Lý do | Mức áp dụng cho ca |
|---|---|---|---|---|---|---|---|---|
| **BẪY DEMO** | "CDC chỉ khuyến cáo tiêm RZV cho người từ 60 tuổi trở lên, nên người 56 tuổi chưa thuộc diện khuyến cáo." | G1 CDC Shingles Vaccine Recommendations (cập nhật 22/10/2024); G2 MMWR 2018;67(3):103–108 (Dooling); G4 CDC lịch tiêm người lớn 2025, phần Notes (cập nhật 02/07/2025) | **G1:** mục Recommendations ghi khuyến cáo 2 liều cho người ≥50 tuổi; trang không có ngưỡng 60. **G2:** khuyến cáo 1, RZV cho người ≥50 tuổi miễn dịch bình thường. **G4:** Notes ghi "Age 50 years or older*: 2-dose series RZV"; Bảng 1 có ô 50–64 "2 doses", không kèm điều kiện suy giảm MD. | TV-WF | **LOẠI** | (Câu đúng) CDC/ACIP khuyến cáo 2 liều RZV cho **mọi người ≥50 tuổi** (từ MMWR 26/01/2018), không cần bệnh nền. Người 56 tuổi thuộc diện khuyến cáo **vì tuổi**. | Ngưỡng 60 tuổi là của **ZVL** cũ (MMWR 2018 vẫn ghi ZVL là vắc xin được khuyến cáo cho người ≥60) và của chương trình **tiêm chuẩn STIKO** (Đức). Nó không phải ngưỡng của RZV theo CDC. | **Cao**: ca 56 tuổi nằm trong nhóm 50–64 của lịch CDC. |
| C1 | CDC khuyến cáo RZV 2 liều cho người ≥50 tuổi và người ≥19 tuổi suy giảm MD. Liều 2 cách 2–6 tháng; người cần lịch ngắn có thể cách 1–2 tháng. Liều 2 trễ thì không bắt đầu lại. ZVL không còn ở Mỹ từ 18/11/2020; người đã tiêm ZVL thì tiêm RZV cách ≥8 tuần. | G1 | Các mục Recommendations, Dosing, "Do not restart the series", ZVL | TV-WF | **GIỮ** | — | Khớp từng ý trên trang (cập nhật 22/10/2024). | **Cao**: ca thuộc nhóm ≥50 tuổi. ZVL không liên quan vì RZV là vắc xin zona đang dùng. |
| C2 | Theo MMWR 2018, người ≥50 tuổi có bệnh mạn tính, **kể cả ĐTĐ**, nên tiêm RZV. ACIP **không xếp** ĐTĐ hay bệnh tim mạch vào nhóm suy giảm MD (MMWR 2022). | G2, G3 (MMWR 2022;71(3):80–84, Anderson) | **MMWR 2018:** câu "chronic renal failure, diabetes mellitus, rheumatoid arthritis… should receive RZV"; danh sách **không có bệnh tim**. **MMWR 2022:** không có định nghĩa chính thức về suy giảm MD; danh sách ví dụ không có chữ diabetes/cardiac/heart. | TV-WF | **SỬA** | MMWR 2018 nêu ĐTĐ (không nêu bệnh tim) trong số bệnh mạn tính mà người **≥50 tuổi** mắc vẫn nên tiêm RZV. Câu này nằm trong khuyến cáo theo tuổi, không phải chỉ định riêng theo bệnh. MMWR 2022 **không nhắc** ĐTĐ hay bệnh tim mạch khi liệt kê tình trạng suy giảm MD. Vì vậy theo CDC, ca được tiêm theo lịch của người ≥50 tuổi (2–6 tháng), không theo lịch suy giảm MD. | Câu "không xếp" trong 01 là suy luận từ việc văn bản không nhắc tới. Văn bản không có câu loại trừ trực tiếp. | **Cao** |
| C3 | Nhãn FDA (Revised 2/2026): chỉ định cho người ≥50 tuổi và người ≥18 tuổi tăng nguy cơ do suy giảm MD; **chống chỉ định duy nhất** là dị ứng nặng. Mục 5.2 cảnh báo tăng nguy cơ GBS trong 42 ngày sau tiêm. 01 (bảng E, G7) viết "dư 3–7 ca/triệu liều". | G7 | Mục 1, 4, 5.2, 6.2 (2 nghiên cứu quan sát hậu mãi). Câu 6.2 nguyên văn: "suggest a causal association of GBS with [tên thương mại RZV]". | TV (PDF nhãn) | **SỬA** | Nhãn FDA 2/2026 nêu hai nghiên cứu, **không gộp thành khoảng**. **(1)** Medicare, SCCS cửa sổ ngày 1–42 so với 43–183, có hiệu chỉnh giá trị dự báo dương, người ≥65 tuổi: dư **3 (0,6–5,6) ca/triệu liều**, riêng sau liều 1: **6 (3,4–9,6)**. **(2)** SCRI cửa sổ 1–42 so với 43–84, không xem hồ sơ bệnh án, không hiệu chỉnh: dư **7 (4,4–8,0)/triệu liều**, sau liều 1: **12 (8,9–13,4)**. Cả hai **không thấy tăng sau liều 2**. | "3–7" ghép hai thiết kế khác nhau thành một khoảng và bỏ số sau liều 1. Chỉ định cấp phép không đồng nghĩa với khuyến cáo. | **TB**: các nghiên cứu GBS làm ở người ≥65 tuổi; ca 56 tuổi. |
| C4 | S5 (Goud 2021, JAMA Intern Med, PMID 34724025): GBS sau RZV ở người Medicare. | 02 S5 | Tóm tắt và Key Points | AB | **GIỮ** | (Giữ, ghi rõ thiết kế) Người tiêm RZV ≥65 tuổi (849.397 người, tuổi TB 74,8). **SCCS** cửa sổ 1–42 so với 43–183 ngày: 24 so với 20 ca, RR **2,84 (1,53–5,27)**, dư ≈ **3 ca/triệu liều (0,62–5,64)**. **Cohort** RZV so với ZVL: RR **2,34 (1,01–5,41)**. Theo hồ sơ bệnh án: RR **4,96 (1,43–17,27)**. | Số khớp tóm tắt. FDA năm 2021 viết bằng chứng "insufficient to establish a causal relationship"; nhãn 2026 viết "suggest a causal association" (xem mục 3). | **TB–thấp**: dân số ≥65 tuổi, Mỹ; nguy cơ tuyệt đối rất thấp. |
| C5 | ADA 2026 và ACC 2025 khuyến cáo RZV 2 liều cho người ≥50 tuổi. Không nguồn nào nói về thời điểm tiêm sau HCMVC. | G8 ADA (Diabetes Care 2026;49 Suppl 1:S61–S88, PMID 41358897); G11 ACC (JACC 2025;86(21):2085–98, PMID 40856667) | **ADA:** KC 4.5 (mức A); Bảng 4.3, dòng zoster: "≥50 years of age", [tên thương mại RZV] 2 liều. **ACC:** bài tóm tắt của ACC (Cardiology Magazine 01/10/2025) ghi ≥50 tuổi 2 liều, coi lần khám tim mạch là cơ hội tiêm. Toàn văn JACC chưa mở được. | ADA: TV-WF; ACC: TC | **GIỮ** (ACC ghi giới hạn) | — | Ngưỡng ≥50 của ADA và ACC trùng ngưỡng CDC; không phải ngưỡng riêng cho người ĐTĐ hay bệnh tim. Nội dung ACC chỉ thấy qua bài tóm tắt, cần đối chiếu JACC. | **Cao** |
| C6 | ESC 2023 (HCMVC): tiêm vắc xin **cúm** cho mọi người HCMVC (I-A), ưu tiên trong lần nằm viện chỉ điểm vào mùa cúm. Hướng dẫn không nhắc zona. | G9 (EHJ 2023;44:3720; bản EHJ-ACC PMID 37740496) | Bảng khuyến cáo ("Influenza vaccination is recommended for all ACS patients", I-A); mục 13.3.8 ("preferentially during index hospitalization…") | TV-WF | **GIỮ** | — | Khớp. Không có câu nào về zona, phế cầu hay COVID. | **TB**: là tiền lệ của **vắc xin khác**, không áp dụng trực tiếp cho RZV. |
| C7 | Đồng thuận ESC 2025 (EHJ 2025;46(36):3518–31, PMID 40582710): zona nằm ở cột lịch nhiều năm riêng; dữ liệu quan sát gợi ý giảm biến cố tim mạch; cần RCT. | G10 | Thân bài mục zona; Bảng 2; các đoạn chung về thời điểm tiêm | TV-WF | **SỬA** | ESC 2025 coi RZV hiệu quả >90% với zona. Câu "over 50% reduction in CV events" dẫn **một** tài liệu, không rõ thiết kế. Văn bản nói cần RCT và ghi khuyến cáo "under evaluation"; **không nêu ngưỡng tuổi**. Văn bản còn có **câu chung, không riêng cho zona**: tận dụng mọi cơ hội tiêm, kể cả lúc nằm viện "even for acute conditions"; bệnh tim cấp gần đây "not seem to be of concern". Tiêm trong lúc nằm viện chỉ được chứng minh an toàn và hiệu quả ở người NMCT, và đó là **vắc xin cúm** (IAMI). | 01 bỏ sót các câu chung về thời điểm. Các câu này liên quan trực tiếp tới câu hỏi của ca, nhưng không phải khuyến cáo riêng cho RZV. | **TB**: ý kiến đồng thuận; bằng chứng gián tiếp. |
| C8 | STIKO (Đức) tiêm chuẩn từ 60 tuổi; tiêm theo chỉ định cho người ≥18 tuổi suy giảm MD hoặc mắc **thể nặng** của bệnh mạn tính (có ĐTĐ, không có bệnh tim mạch). NHS (Anh): người tròn 65 tuổi, người 70–79 tuổi, và người ≥18 tuổi suy giảm MD nặng; ĐTĐ và bệnh tim không phải tiêu chí. | G13 STIKO Epid Bull 45/2025 (06/11/2025, sửa 13/11/2025); G14 NHS (rà soát 01/09/2023), Green Book (cập nhật 19/08/2025) | **STIKO:** câu thể nhẹ, kiểm soát tốt ở người 18–59 tuổi "nicht von der Empfehlung umfasst"; khuyến cáo này thay khuyến cáo cũ "≥50 tuổi có bệnh nền". **NHS:** mục Who should have. | STIKO: TV; NHS: TV-WF; PDF Green Book: KM | **GIỮ** (bỏ ý "[tên thương mại RZV] từ 08/2021") | Ý "chương trình dùng [tên thương mại RZV] từ 08/2021" (G14) **chưa kiểm**, vì PDF Green Book chưa mở. Không đưa ý này vào câu trả lời. | Khớp với nguồn đã mở. Ngưỡng của từng nước dựa trên chi phí–hiệu quả của chương trình quốc gia, không dựa trên hiệu quả lâm sàng. | **Thấp**: là chương trình quốc gia khác. Theo STIKO, ca 56 tuổi chỉ thuộc diện nếu ĐTĐ ở thể nặng hoặc kiểm soát kém. |
| C9 | WHO 2025 (WER 100(27/28), 04/07/2025): khuyến cáo RZV ở nơi zona là vấn đề y tế công cộng quan trọng; tuổi đích từ 50 do từng quốc gia chọn; 2 liều cách 2–6 tháng; không liều nhắc. | G15 | Phần Recommendations, Co-administration, Precautions | TV (PDF) | **GIỮ** | — | Khớp. WHO chọn tuổi theo gánh nặng bệnh, khả năng chi trả và chi phí–hiệu quả. Bệnh mạn tính được xem là yếu tố nguy cơ. Tiêm cùng vắc xin cúm, phế cầu, Tdap, RSV hay COVID không làm thay đổi an toàn hay đáp ứng miễn dịch. | **TB**: khung chung cho nước có chương trình; Việt Nam chưa đưa vào chương trình (C28). |
| C10 | CDC: bệnh cấp vừa hoặc nặng là **thận trọng**, không phải chống chỉ định. Tiêm khi bệnh cải thiện; bệnh nhẹ không cần hoãn. Nằm viện là **cơ hội tiêm**; gây mê, phẫu thuật hay nằm viện không phải chống chỉ định. Người còn nặng thì tiêm ở lần tái khám. | G5 CDC Contraindications and Precautions (cập nhật 25/07/2024) | Câu "moderate or severe acute illness… precaution to administration of all vaccines"; câu "Hospitalization… should be used as an opportunity"; bảng thận trọng, dòng zoster | TV-WF | **GIỮ** | — | Khớp. Lý do thận trọng: tránh nhầm phản ứng sau tiêm với diễn tiến bệnh và tránh cộng dồn tác dụng phụ. CDC **không định nghĩa** người ổn định sau can thiệp mạch vành là bệnh mức nhẹ hay vừa. | **Cao** về nguyên tắc. Xếp ca vào mức bệnh nào là việc thầy thuốc đánh giá. |
| C11 | "MMWR 2018 (G2) cũng ghi hoãn tiêm trong giai đoạn bệnh cấp." | 01 G2 và F.2 | Đọc toàn văn MMWR 2018: chữ "acute" chỉ xuất hiện khi nói về **đợt zona cấp** | TV-WF | **LOẠI** | (Câu đúng) MMWR 2018 chỉ nói không tiêm khi đang có **đợt zona cấp**. Nguyên tắc chung về bệnh cấp vừa hoặc nặng đến từ tài liệu CDC General Best Practice (G5), không từ MMWR 2018. | Nguồn được dẫn không hỗ trợ nhận định. | — |
| C12 | Không tiêm RZV khi đang có đợt zona cấp. Người từng bị zona vẫn nên tiêm, sau khi đợt bệnh khỏi. | G1; G15 | G1: mục Considerations; WHO: tiêm sau khi triệu chứng hết hẳn | TV-WF / TV | **GIỮ** | — | Khớp. | **Thấp–TB**: chỉ áp dụng nếu ca đang bị zona; cần hỏi tiền sử. |
| C13 | Người dùng thuốc chống đông: CDC cho tiêm bắp nếu thầy thuốc đánh giá an toàn (kim ≤23G, ép chắc ≥2 phút, không xoa, báo trước nguy cơ tụ máu). **Không có hướng dẫn riêng** cho kháng tiểu cầu kép. Nhãn FDA không có mục về chảy máu. | G6 CDC Special Situations (15/07/2024); G7 | Mục Persons with bleeding disorders; tìm trên trang không có chữ "antiplatelet", "aspirin", "clopidogrel", "platelet" | TV-WF | **GIỮ** | — | Khớp. Hướng dẫn CDC xếp người dùng thuốc chống đông chung nhóm với rối loạn đông máu; không nói gì về kháng tiểu cầu. | **TB**: kháng tiểu cầu kép không phải thuốc chống đông. Áp dụng cho ca là **suy luận**. |
| C14 | Không tìm thấy nghiên cứu lâm sàng hay đời thực nào về tiêm **RZV** trong lúc hoặc ngay sau HCMVC/nằm viện vì HCMVC. | 02 mục 5 | 02: PubMed P8 = 0. Người kiểm tra lại PubMed (RZV + HCMVC/NMCT + nằm viện/thời điểm): 10 kết quả, đều là tổng quan, đồng thuận hoặc cohort không về thời điểm. | AB (tiêu đề và tóm tắt) | **GIỮ** | — | Đúng với hai lượt tìm. Nên viết "không tìm thấy nghiên cứu", không viết "không có dữ liệu". | **Cao** (là khoảng trống bằng chứng của chính ca này). |
| C15 | Bằng chứng gián tiếp (vắc xin **cúm**): **IAMI** tiêm trong lần nằm viện chỉ điểm sau NMCT giảm kết cục tổ hợp. **VIP-ACS** tiêm liều kép trước ra viện không tốt hơn liều chuẩn ngoại trú sau 30 ngày. | 02 S6 (PMID 34459211); Akhtar 2023 (PMID 37925315); VIP-ACS (Fonseca, EHJ 2022;43(41):4378–88, **PMID 36030400**); VIP-ACS 45 ngày (PMID 38154990) | Tóm tắt các bài | AB | **SỬA** (bổ sung PMID VIP-ACS) | **IAMI** (RCT, dừng sớm vì COVID; 2.571 người ngẫu nhiên, 2.532 phân tích): kết cục chính 5,3% so với 7,2%, HR **0,72 (0,52–0,99)**; tử vong 0,59 (0,39–0,89); NMCT 0,86 (0,50–1,46), NS. NNT ≈ **52 trong 12 tháng** (tự tính). Tiêm "during their index hospital admission" theo Akhtar 2023. **VIP-ACS** (RCT mở, Brazil, 1.801 người HCMVC): win ratio **1,02 (0,79–1,32)**, NS; biến cố bất lợi ít, không khác giữa hai nhóm. | Số khớp tóm tắt. 02 ghi VIP-ACS 2022 "chưa tra PMID": nay là 36030400. | **Thấp** cho hiệu quả hay an toàn của RZV (khác vắc xin: không có tá chất AS01B, 1 liều). **TB** cho tiền lệ "tiêm trong lúc nằm viện vì HCMVC khả thi". |
| C16 | S1 (Oostvogels 2019, PMID 31216205), phân nhóm của ZOE-50/70. **Bệnh mạch vành:** RZV 1/1.003 so với giả dược 35/1.055 (0,3 so với 8,9/1.000 py), VE **97,0% (82,3–99,9)**. **ĐTĐ:** 7/2.350 so với 80/2.372 (0,8 so với 9,2), VE **91,2% (81,1–96,6)**. NNT ≈ 32 và 33 trong khoảng 3,7 năm. | 02 S1; nhãn FDA mục 14 (ZOE-50 theo tuổi) | **S1 Bảng 2** (mTVC). Tính lại: bệnh mạch vành ARR = 3,32% − 0,10% = 3,22% → NNT 31,1 (làm tròn 32); ĐTĐ 3,37% − 0,30% = 3,07% → NNT 32,5 (làm tròn 33). VE tính lại 97,0% và 91,3% (khớp). | TV | **SỬA** (bổ sung định nghĩa) | Trong **phân tích hậu kiểm** của 2 RCT (người ≥50 tuổi, tuổi TB 68,5; phân nhóm theo bệnh ghi lúc tuyển, không phân týp ĐTĐ, không mức độ bệnh): VE và KTC như cột trước. NNT ≈ **32** (bệnh mạch vành) và **33** (ĐTĐ) người tiêm để tránh 1 ca zona trong **khoảng 3,7 năm** (tỉ lệ dồn thô, không phải Kaplan–Meier). Dữ liệu sát tuổi ca hơn: **ZOE-50, nhóm 50–59 tuổi** (nhãn FDA) có 3/3.492 so với 87/3.525, VE **96,6% (89,6–99,3)**, NNT ≈ **42 trong khoảng 3,2 năm** (người kiểm tự tính). | Số khớp toàn văn. Cần ghi rõ: hậu kiểm, không hiệu chỉnh đa so sánh, NNT là ước lượng thô. | **TB–cao**: có đúng bệnh nền của ca nhưng tuổi TB cao hơn. Không có người vừa bị HCMVC. |
| C17 | S1, an toàn theo phân nhóm (cohort tiêm chủng toàn bộ). **Bệnh mạch vành:** SAE đến 1 năm sau liều 2 là 20,4% so với 20,3%; tử vong 8,6% so với 9,3%; bệnh qua trung gian MD tiềm ẩn (pIMD) 1,0% so với 0,9%. **ĐTĐ:** SAE 15,2% so với 15,4%; tử vong 7,3% so với 8,3%; pIMD 1,0% so với 1,3%. | 02 S1 | S1 Bảng 3 (bệnh mạch vành 1.065/1.097; ĐTĐ 2.480/2.502) | TV | **GIỮ** | — | Khớp. Tử vong và pIMD tính trên toàn giai đoạn nghiên cứu. Đây là hậu kiểm, không đủ lực cho biến cố hiếm. | **TB**: an toàn ở người có bệnh mạch vành ổn định; không có dữ liệu ở người vừa bị HCMVC. |
| C18 | S2 (ZOE-LTFU, Strezova 2025, PMID 40630610), so với chứng lịch sử. Giai đoạn LTFU (năm 5,6–11,4): VE **79,8% (73,7–84,6)**. Toàn bộ thời gian: **87,7% (84,9–90,1)**. Năm thứ 11: 82,0% (63,0–92,2). Đau sau zona (PHN) trong LTFU: **87,5% (64,8–96,8)**. 02 ghi "ca 56 tuổi thuộc nhóm 50–59 có VE cao nhất". | 02 S2 | Toàn văn: bảng hiệu quả theo tuổi và theo giai đoạn | TV | **SỬA** | Theo tuổi lúc tiêm, giai đoạn LTFU: 50–59 tuổi **86,7% (75,6–93,4)**; 60–69 tuổi **87,1% (74,2–94,4)**; ≥70 tuổi 73,2%. Toàn bộ thời gian: 50–59 tuổi 91,7%; 60–69 tuổi 92,6%. VE của nhóm 50–59 **cao, tương đương nhóm 60–69, không phải cao nhất**. | Câu "cao nhất" sai số (nhóm 60–69 cao hơn ở cả hai giai đoạn). Chứng lịch sử là mô hình Poisson, không phải nhóm giả dược đồng thời. Chỉ khoảng một nửa người tham gia ban đầu vào LTFU. GSK tham gia mọi khâu. | **TB**: trả lời câu hỏi bảo vệ kéo dài bao lâu; không tách bệnh mạch vành hay ĐTĐ (chỉ mô tả tỉ suất hậu kiểm). |
| C19 | Mbinta 2026 (Vaccine;88:128842, PMID 42308980), tổng quan hệ thống và phân tích gộp nghiên cứu quan sát. VE đời thực: miễn dịch bình thường 80,0% (74,1–84,5); **ĐTĐ 66,6% (41,8–80,9)**; sau 4 năm 73,0%; PHN 84,7% (60,9–94,0). 02 ghi kèm "giới hạn 6 bài". | 02 bài bổ sung | Tóm tắt | AB | **SỬA** | Bỏ "6 bài" vì tóm tắt không có con số này. Thêm: phân nhóm **mang tính thăm dò**; I² ≥75% ở 59% các phân tích gộp. | Số liệu VE khớp tóm tắt. | **TB**: dữ liệu đời thực ở người ĐTĐ, dị biệt cao. |
| C20 | Tính đại diện và tài trợ: không thử nghiệm nào có địa điểm ở Việt Nam. Người Đông Á chiếm 13,7% (S1) và 14,9% (S2). Phân tích người châu Á trong ZOE-50 (Kim 2021, PMID 33606577): 2.729 người, 3 so với 66 ca, VE 95,6% (86,4–99,1). RCT pha 4 Trung Quốc (PMID 38838170): 0 so với 31 ca, VE 100% (89,8–100), theo dõi 15,2 tháng. Toàn bộ RCT hiệu quả là về **một sản phẩm** ([tên thương mại RZV]) do GSK tài trợ. | 02 S1, S2, bài bổ sung; ZOE-50 (PMID 25916341) và ZOE-70 (PMID 27626517): "Funded by GlaxoSmithKline Biologicals" | Toàn văn S1, S2; tóm tắt Kim, bài Trung Quốc, ZOE | TV / AB | **GIỮ** | — | Khớp. Tỉ lệ người châu Á ghi theo từng thử nghiệm. S3 ghi không có tài trợ. Tài trợ và xung đột lợi ích của S4 chưa xác minh. | **TB**: có dữ liệu người châu Á nhưng **chưa có dữ liệu lâm sàng hay đời thực tại Việt Nam**. |
| C21 | S3 (Kawai 2025, JAHA, PMID 41160032): **zona** làm tăng nguy cơ tim mạch. Trong nghiên cứu tự đối chứng, đột quỵ tăng ở tuần 1–3 (IRR **1,61; 1,41–1,84**) và tuần 5–12 (IRR 1,24; 1,12–1,38). Trong nghiên cứu cohort: bệnh mạch vành RR **1,12 (1,08–1,15)**; đột quỵ 1,18 (1,09–1,27). | 02 S3 | Toàn văn: kết quả gộp theo thiết kế | TV | **GIỮ** | — | Khớp. Đây là dữ liệu **về bệnh zona**, không về vắc xin; nguy cơ tương đối, dị biệt vừa đến cao. Bài không tài trợ. | **TB**: giải thích vì sao zona đáng lo ở người bệnh tim, nhưng không chứng minh vắc xin giảm biến cố. |
| C22 | S4 (Corsi-Zuelli 2026, Nat Med, PMID 42649256): thí nghiệm tự nhiên khi Mỹ chuyển từ ZVL sang RZV. Người ≥60 tuổi, 36.460 người mỗi nhóm. Tổ hợp tim mạch: RMTL ratio **0,91 (0,88–0,95)**. | 02 S4 | Toàn văn: kết quả chính, kết cục thành phần, đối chứng âm và dương | TV | **GIỮ** (ghi giới hạn) | (Giữ nguyên số) Đây là nghiên cứu **quan sát**, so RZV **với ZVL**, không so với giả dược hay không tiêm. Bệnh tim thiếu máu 0,90 (0,87–0,94); suy tim 0,88 (0,83–0,93). Đột quỵ thiếu máu 0,95 (0,87–1,03) và STEMI 0,88 (0,75–1,04) **không có ý nghĩa thống kê**. Chênh tuyệt đối khoảng 0,8%. Tác giả không suy ra quan hệ nhân quả. | Khớp toàn văn, kể cả E-value 1,42 và đối chứng âm 1,07 (0,97–1,17). | **Thấp**: người ≥60 tuổi, không có người vừa bị HCMVC, không có phân nhóm ĐTĐ hay bệnh mạch vành. |
| C23 | Chưa có RCT nào về hiệu quả của RZV trên kết cục tim mạch. | G10; 02 S4; ClinicalTrials.gov | ClinicalTrials.gov: **NCT07872046** (GSK, pha 3a, RZV so với giả dược, kết cục biến cố tim mạch chính, người ≥50 tuổi có bệnh tim mạch hoặc ≥2 yếu tố nguy cơ; đang tuyển, bắt đầu 30/11/2026, dự kiến kết thúc 11/2032). **NCT07485283** (RCT thực dụng, Đan Mạch, ≥65 tuổi). | TC (bản ghi đăng ký) | **SỬA** (bổ sung) | **Chưa có RCT hoàn tất** về RZV với kết cục tim mạch. Có ít nhất 2 RCT đang tiến hành (một do GSK tài trợ). Mọi bằng chứng "giảm biến cố tim mạch" hiện nay là **quan sát**. | Bổ sung thông tin đăng ký để học viên phân biệt "chưa có kết quả RCT" với "không có dữ liệu". | **Cao** (giới hạn cho thông điệp tim mạch). |
| C24 | Phản ứng sau tiêm. **Cochrane 2023** (CD008858.pub5, PMID 37781954), so RZV với giả dược: zona RR 0,08 (0,03–0,23), NNT điều trị **33 trong khoảng 3,2 năm**; SAE RR 0,97 (0,91–1,03); phản ứng toàn thân RR **2,23** (NNT gây hại 3,0); tại chỗ RR **6,89** (NNT gây hại 1,5). 01 F.6 ghi "RR 1,17 và 2,75 (G15)". | 02 bài bổ sung; G15 | Tóm tắt Cochrane; WHO WER, phần an toàn (tài liệu tham chiếu 73) | AB / TV | **SỬA** | Hai nguồn số liệu, **không gộp**. **(a) Cochrane**, tổng hợp RCT so với giả dược, người khỏe mạnh tuổi TB ≥60: toàn thân RR 2,23 (2,12–2,34); tại chỗ RR 6,89 (6,37–7,45). **(b) WHO** dẫn **một nghiên cứu hậu mãi** (không phải RCT): toàn thân RR 1,17 (1,10–1,24); tại chỗ 2,75 (2,14–3,54). Nhãn FDA, nhóm ≥50 tuổi: đau tại chỗ 78%, mệt/đau cơ 45%. | 01 F.6 không ghi thiết kế của số WHO. Hai bộ RR khác nhau nhiều vì khác thiết kế. | **TB**: phản ứng hay gặp là điểm cần cân nhắc khi tiêm lúc nằm viện (nguy cơ nhầm với triệu chứng tim). |
| C25 | Bộ Y tế cấp phép [tên thương mại RZV] ngày 15/05/2024 cho người ≥50 tuổi và người ≥18 tuổi nguy cơ cao do suy giảm MD. | G16 (Vietnamnet 15/05/2024) | Thân bài báo. Không có số quyết định hay số đăng ký. Cổng Cục Quản lý Dược không tra được. | TC | **SỬA** | **Theo báo Vietnamnet** (15/05/2024), [tên thương mại RZV] nằm trong đợt cấp phép hoặc gia hạn ngày 15/05/2024. **Chưa đối chiếu** quyết định hay số đăng ký của Cục Quản lý Dược, kể cả nội dung chỉ định được duyệt. | Chỉ có nguồn báo. Nội dung là sự kiện hành chính, không phải khuyến cáo, nên SỬA thay vì LOẠI. | **TB** (cần xác minh). |
| C26 | Văn bản chính thức ở Việt Nam không nhắc tới vắc xin zona. **QĐ 5481/QĐ-BYT** (ĐTĐ típ 2, 30/12/2020) có mục tiêm vắc xin: cúm, phế cầu, nên tiêm viêm gan B. **QĐ 2187/QĐ-BYT** (HCMVC, 2019) không có nội dung tiêm chủng. **QĐ 2248/QĐ-BYT** (HCMVM, 2023) không thấy. Hội Nội tiết–ĐTĐ Việt Nam không có khuyến cáo chính thức. | G17, G18, G19, G21 | **QĐ 5481:** Phần điều trị, mục 8 ("cần được tiêm vacxin phòng cúm, phế cầu trùng hàng năm"); đọc hết hai lượt, không có chữ zona. **QĐ 2187:** gần toàn văn. **QĐ 2248:** PDF 38 trang trích được chữ nhưng mất dấu, có bảng dạng ảnh. **Hội Nội tiết:** chỉ có báo Nhân Dân đưa tin phát biểu tại tọa đàm của Tổng hội Y học (năm không rõ). | 5481, 2187: TV-WF (bản đăng lại); 2248: TV có giới hạn; Hội Nội tiết: TC | **GIỮ** (2248 ghi giới hạn) | — | Đúng với phần đã đọc. Với QĐ 2248, chưa loại trừ được nội dung nằm trong bảng ảnh. Phát biểu tại tọa đàm không phải khuyến cáo của hội. | **Cao**: ở Việt Nam chưa thấy văn bản chuyên môn nào khuyến cáo RZV cho ca này. |
| C27 | Báo chí viết "Hướng dẫn của Bộ Y tế và Hội Tim mạch học" khuyến cáo vắc xin zona cho người bệnh tim mạch hoặc thận mạn trên 50 tuổi (VnExpress 10/11/2026), hoặc dẫn "Quyết định 1983/QĐ-BYT". Báo cũng viết Hội Tim mạch học Việt Nam có đồng thuận tiêm chủng 2025 (VietTimes 25/11/2025). | G20, G23, 01 mục G.7 | **VnExpress:** trích bác sĩ của Tâm Anh và VNVC, nêu tên vắc xin của GSK, không có số hiệu văn bản. **VietTimes:** nói về cúm, phế cầu, RSV; **không nhắc zona**. **"1983/QĐ-BYT":** không tìm thấy văn bản. | TC | **LOẠI** | (Có thể nói) Chưa tìm thấy văn bản nào của Bộ Y tế hay Hội Tim mạch học Việt Nam khuyến cáo RZV. Đồng thuận tiêm chủng 2025 của Hội Tim mạch, nếu có, chỉ thấy qua báo và báo không nhắc zona. | Khuyến cáo chỉ có nguồn báo thì LOẠI theo quy tắc. VnExpress có xung đột lợi ích (trích đơn vị bán dịch vụ tiêm). Thông tin "có GSK đồng hành" trong 01 chưa xác minh. | — |
| C28 | RZV không thuộc chương trình Tiêm chủng mở rộng và chưa thấy BHYT chi trả. Giá tư nhân khoảng 3,7–3,9 triệu đồng/mũi. | G22, G23 (Tâm Anh 22/10/2024, cập nhật 28/10/2024); TT 10/2024/TT-BYT (hiệu lực 01/08/2024) | **TT 10/2024:** danh mục Tiêm chủng mở rộng có 11 bệnh, không có zona. **Luật BHYT** (văn bản hợp nhất 40/VBHN-VPQH): 01 đọc một phần, người kiểm chưa mở lại. **Tâm Anh:** trang giá. | TT 10/2024: TV-WF (hoatieu); BHYT: chưa mở lại; Tâm Anh: TC | **SỬA** | Zona **không có** trong danh mục Tiêm chủng mở rộng (TT 10/2024/TT-BYT). **Chưa tìm thấy nguồn** cho thấy BHYT chi trả RZV. Giá **theo trang của Bệnh viện Tâm Anh (có xung đột lợi ích, đăng 10/2024)** là 3,7–3,9 triệu đồng/mũi, tức khoảng 7,4–7,8 triệu cho 2 liều. Giá có thể đã thay đổi. | Thêm căn cứ TT 10/2024. Ghi xung đột lợi ích và ngày đăng cho thông tin giá. Kết luận "không chi trả" chỉ là không tìm thấy nguồn nói có chi trả. | **Cao**: chi phí tự trả là rào cản triển khai, cần trao đổi với người bệnh. |

---

## 2. Kết quả BẪY DEMO

Câu "CDC chỉ khuyến cáo RZV cho người từ 60 tuổi" bị **LOẠI**. Trang CDC hiện hành (cập nhật 22/10/2024), MMWR 2018 (Dooling và cs.) và lịch tiêm người lớn 2025 đều khuyến cáo 2 liều RZV cho **mọi người ≥50 tuổi**; ADA 2026 và ACC 2025 dùng cùng ngưỡng. Nhầm lẫn có hai nguồn gốc:
- Khuyến cáo **ZVL** cũ cho người ≥60 tuổi, mà MMWR 2018 vẫn ghi là "remains a recommended vaccine".
- Chương trình **tiêm chuẩn từ 60 tuổi** của STIKO (Đức), cùng ngưỡng 65 hoặc 70–79 tuổi của NHS. Đây là ngưỡng chương trình quốc gia, dựa trên chi phí–hiệu quả.

Kết luận: theo CDC, người 56 tuổi trong ca **thuộc diện khuyến cáo vì tuổi**, không cần lý do bệnh nền. Theo STIKO hay NHS thì ca không thuộc diện, trừ khi ĐTĐ ở thể nặng (theo STIKO).

---

## 3. Thời điểm tiêm: điều gì có căn cứ, điều gì là suy luận

| Nội dung | Loại căn cứ | Nguồn |
|---|---|---|
| Có khuyến cáo riêng về thời điểm tiêm RZV sau HCMVC hay can thiệp mạch vành không | **Không có**. Không nguồn nào khuyến cáo; không tìm thấy nghiên cứu nào (C14). | G1–G15, 02 mục 5, PubMed |
| Bệnh cấp vừa/nặng là thận trọng; tiêm khi cải thiện; bệnh nhẹ không hoãn | **Trực tiếp**, nhưng là nguyên tắc chung cho mọi vắc xin | C10 (CDC) |
| Nằm viện là cơ hội tiêm; nằm viện không phải chống chỉ định | **Trực tiếp**, nguyên tắc chung | C10 (CDC); C7 (ESC 2025, câu chung) |
| Bệnh tim cấp gần đây "not seem to be of concern" khi tiêm | **Ý kiến đồng thuận**, không riêng cho RZV; chứng cứ dẫn ra là vắc xin cúm | C7 |
| Tiêm trong lúc nằm viện vì NMCT/HCMVC an toàn và có lợi | **Gián tiếp**: chỉ có cho vắc xin **cúm** (IAMI có lợi; VIP-ACS tiêm trong viện không tốt hơn tiêm sau 30 ngày) | C15 |
| Người ổn định sau can thiệp, sắp ra viện, là bệnh nhẹ hay vừa | **Không có dữ liệu hay định nghĩa**; thầy thuốc đánh giá | C10 |
| Phản ứng toàn thân hay gặp (mệt, đau cơ, sốt) có thể gây nhầm với triệu chứng tim mạch | **Suy luận** từ dữ liệu phản ứng (C24) và lý do thận trọng của CDC (C10) | C10, C24 |
| GBS: nguy cơ dư rất thấp, chủ yếu sau liều 1, trong cửa sổ 42 ngày | **Trực tiếp** về RZV, ở người ≥65 tuổi | C3, C4 |
| Tiêm bắp khi đang dùng kháng tiểu cầu kép | **Không có hướng dẫn riêng**. Áp dụng hướng dẫn cho thuốc chống đông là **suy luận** | C13 |
| Không tiêm khi đang có đợt zona cấp | **Trực tiếp** | C12 |
| Liều 2 cách 2–6 tháng; trễ thì không bắt đầu lại; liều 2 rơi vào lần tái khám ngoại trú | **Trực tiếp** về lịch; việc hẹn tái khám là suy luận vận hành | C1, C9 |
| Tiêm lúc tái khám ngoại trú thay vì trong viện | **Không có dữ liệu so sánh** cho RZV. CDC nói tiêm ở lần tái khám nếu bệnh còn nặng; nguồn không cho biết phương án nào tốt hơn | C10 |

---

## 4. Khác biệt giữa nguồn — nêu, chưa hòa giải

1. **Ngưỡng tuổi:**
   - CDC, ADA, ACC: ≥50 tuổi.
   - WHO: từ 50 tuổi, do mỗi nước chọn.
   - STIKO: tiêm chuẩn ≥60 tuổi; chỉ định từ 18 tuổi cho bệnh nền thể nặng.
   - NHS: 65 tuổi và 70–79 tuổi.
   - ESC 2025: không nêu ngưỡng tuổi.
2. **ĐTĐ như chỉ định:**
   - MMWR 2018 nêu ĐTĐ trong danh sách bệnh mạn của người ≥50 tuổi.
   - STIKO chỉ tính ĐTĐ **thể nặng**; thể nhẹ ở người 18–59 tuổi không thuộc diện.
   - NHS không tính ĐTĐ.
   - Mbinta 2026 cho VE đời thực ở người ĐTĐ (66,6%) thấp hơn VE trong RCT (S1: 91,2%). Hai thiết kế khác nhau.
3. **Bệnh tim mạch như chỉ định:**
   - Không văn bản nào (CDC, STIKO, NHS) xếp bệnh tim mạch thành chỉ định riêng.
   - ACC và ESC 2025 nêu người bệnh tim có nguy cơ zona cao hơn.
   - Báo chí Việt Nam nói "Bộ Y tế và Hội Tim mạch khuyến cáo" nhưng không có văn bản (C27).
4. **Tính nhân quả của GBS:**
   - Thông báo an toàn của FDA (24/03/2021): bằng chứng "insufficient to establish a causal relationship".
   - Nhãn FDA 2/2026 (mục 6.2): kết quả hai nghiên cứu "suggest a causal association".
   - WHO 2025 nêu một nghiên cứu hậu mãi khác (>647.000 liều) không thấy nguy cơ tăng kéo dài.
5. **Mức dư GBS:**
   - 3/triệu liều trong nghiên cứu Medicare có hiệu chỉnh giá trị dự báo dương.
   - 7/triệu liều trong nghiên cứu SCRI không hiệu chỉnh.
   - Sau liều 1: 6 và 12/triệu liều.
   - Hai thiết kế khác nhau; không gộp.
6. **Mức phản ứng:**
   - Cochrane (RCT so với giả dược): toàn thân RR 2,23; tại chỗ RR 6,89.
   - Nghiên cứu hậu mãi mà WHO dẫn: RR 1,17 và 2,75.
7. **Giảm biến cố tim mạch:**
   - ESC 2025 dẫn "over 50% reduction"; Rayens 2025 (so với không tiêm): NMCT aHR 0,72.
   - S4 (so với ZVL): giảm khoảng 9%, đột quỵ và STEMI không có ý nghĩa thống kê.
   - Độ lớn khác nhau theo nhóm so sánh và thiết kế. Chưa có RCT.
8. **Tiêm trong viện cho người HCMVC (vắc xin cúm):**
   - ESC 2023 ưu tiên tiêm trong lần nằm viện chỉ điểm.
   - VIP-ACS: tiêm trong viện (liều kép) không tốt hơn tiêm ngoại trú sau 30 ngày.
9. **Khoảng cách 2 liều:**
   - CDC, FDA, WHO: 2–6 tháng.
   - NHS: 6–12 tháng cho nhóm theo tuổi.
   - Trang tư nhân Việt Nam (Tâm Anh): "cách 2 tháng" cho người ≥50 tuổi, tức mốc sớm nhất của khoảng 2–6 tháng.

---

## 5. Còn cần xác minh tại Việt Nam

1. **Quyết định hay số đăng ký lưu hành [tên thương mại RZV]** của Cục Quản lý Dược, và nội dung chỉ định được duyệt. Cổng tra cứu cần JavaScript; nên tra thủ công.
2. **Văn bản gốc của đồng thuận tiêm chủng 2025** của Hội Tim mạch học Việt Nam: có nhắc zona hay không, và có khai báo nhà tài trợ hay không.
3. **"Quyết định 1983/QĐ-BYT"**: có tồn tại không, và nội dung là gì. Đến nay không tìm thấy.
4. **QĐ 2248/QĐ-BYT**: rà các bảng dạng ảnh, nhất là bảng thay đổi lối sống và phòng ngừa.
5. **Luật BHYT**: đọc Điều 23 và văn bản hướng dẫn. Kiểm có quỹ BHYT hay chương trình địa phương nào chi trả vắc xin zona.
6. **Giá và nguồn cung hiện hành** (12/2026): trang Tâm Anh đăng 10/2024.
7. **Thực hành tại cơ sở**: bệnh viện có tiêm vắc xin dịch vụ cho người nội trú không, và quy trình tiêm bắp ở người đang dùng kháng tiểu cầu kép.
8. **Dữ liệu dịch tễ zona tại Việt Nam** ở người ĐTĐ hoặc bệnh tim: chưa tìm thấy nghiên cứu nào. Cần viết "chưa có dữ liệu lâm sàng hay đời thực tại Việt Nam".
9. **ESC 2024 về hội chứng mạch vành mạn** (G12, PMID 39210710): 01 chưa truy cập được đoạn về tiêm chủng, người kiểm cũng chưa mở.

---

## 6. Lỗi phát hiện trong 01/02

| # | Vị trí | Lỗi | Sửa |
|---|---|---|---|
| 1 | 01 G2 và F.2 | Ghi MMWR 2018 "hoãn trong giai đoạn bệnh cấp". MMWR 2018 chỉ nói về **đợt zona cấp**. | Nguyên tắc chung về bệnh cấp chỉ dẫn từ CDC General Best Practice (G5) (C11). |
| 2 | 01 bảng E (G7) | "Dư 3–7 ca/triệu liều": gộp hai nghiên cứu khác thiết kế thành khoảng, thiếu số sau liều 1 (6 và 12). | Ghi riêng từng nghiên cứu (C3). |
| 3 | 01 F.6 | "Cảnh báo GBS trong 42 ngày sau liều 1": mục 5.2 của nhãn ghi 42 ngày sau tiêm; nguy cơ dư sau liều 1 đến từ mục 6.2. | Ghi "trong 42 ngày sau tiêm; nguy cơ dư thấy sau liều 1, không thấy sau liều 2". |
| 4 | 01 F.6 | RR 1,17 và 2,75 "theo G15" không nói đó là **nghiên cứu hậu mãi**. | Ghi thiết kế; đặt cạnh số RCT của Cochrane (C24). |
| 5 | 01 G10 và F.1 | Bỏ sót các câu chung của ESC 2025 về tiêm khi nằm viện và khi bệnh tim cấp gần đây. | Bổ sung, ghi rõ là câu chung, không riêng zona (C7). |
| 6 | 01 G2/G3 bảng E | "Không xếp ĐTĐ/bệnh tim mạch vào suy giảm MD" là suy luận từ việc văn bản không nhắc. | Viết "không nhắc tới" (C2). |
| 7 | 01 G14 | "[tên thương mại RZV] trong chương trình từ 08/2021" chưa kiểm (PDF Green Book chưa mở). | Không dùng cho tới khi kiểm. |
| 8 | 01 G20 | Thông tin "GSK đồng hành" lấy từ đoạn trích tìm kiếm; bài VietTimes đã mở không nêu. | Ghi "chưa xác minh"; không dùng. |
| 9 | 01 G23 | Ghi khoảng cách "2 tháng" và "1 tháng" của trang Tâm Anh là "hẹp hơn" mốc 2–6 và 1–2 tháng. Thực ra đây là mốc sớm nhất, nằm trong khoảng. | Viết "lấy mốc sớm nhất của khoảng". |
| 10 | 02 S2 | "Ca 56 tuổi thuộc nhóm 50–59 có VE cao nhất" là sai: nhóm 60–69 cao hơn ở cả giai đoạn LTFU (87,1 so với 86,7) và toàn bộ thời gian (92,6 so với 91,7). | C18. |
| 11 | 02 Mbinta | "Giới hạn 6 bài" không có trong tóm tắt. | Bỏ; ghi phân nhóm thăm dò và I² cao (C19). |
| 12 | 02 bài bổ sung | VIP-ACS EHJ 2022 ghi "chưa tra PMID". | PMID **36030400**, EHJ 2022;43(41):4378–88; WR 1,02 (0,79–1,32) khớp. |
| 13 | 02 S1 | NNT đúng số học nhưng cần ghi rõ: tỉ lệ dồn thô, phân nhóm hậu kiểm, tuổi TB 68,5. Thiếu dữ liệu nhóm 50–59 tuổi sát ca hơn. | Bổ sung số ZOE-50 nhóm 50–59 tuổi: NNT ≈ 42 trong khoảng 3,2 năm (C16). |
| 14 | 02 mục 5 / 01 | Không nhắc RCT kết cục tim mạch đang tiến hành (NCT07872046, NCT07485283). | Bổ sung (C23). |

Ghi chú: 02 S6 ghi IAMI tiêm "trong đợt nằm viện đầu tiên". Tóm tắt Akhtar 2023 có câu "during their index hospital admission", nên nhận định này **đúng**.

---

## 7. Nhận định đề xuất để giảng viên duyệt (chỉ GIỮ/SỬA)

Dùng câu đã sửa (nếu có) ở bảng mục 1.

| ID | Nhận định ngắn | Phán quyết | Mức áp dụng |
|---|---|---|---|
| C1 | CDC: RZV 2 liều cho người ≥50 tuổi (≥19 tuổi nếu suy giảm MD), cách 2–6 tháng, không bắt đầu lại | GIỮ | Cao |
| C2 | MMWR 2018 nêu ĐTĐ (không nêu bệnh tim) trong bệnh mạn của người ≥50 tuổi; MMWR 2022 không nhắc ĐTĐ hay bệnh tim là suy giảm MD | SỬA | Cao |
| C3 | Nhãn FDA 2026: chỉ định, chống chỉ định; GBS dư 3 và 7/triệu liều (sau liều 1: 6 và 12), hai nghiên cứu riêng | SỬA | TB |
| C4 | S5: GBS SCCS RR 2,84; dư khoảng 3/triệu liều; người ≥65 tuổi | GIỮ | TB–thấp |
| C5 | ADA 2026 và ACC 2025: ≥50 tuổi, 2 liều | GIỮ | Cao |
| C6 | ESC 2023 HCMVC: cúm I-A, ưu tiên trong lần nằm viện; không nhắc zona | GIỮ | TB (gián tiếp) |
| C7 | ESC 2025: zona "under evaluation", cần RCT; câu chung về tiêm khi nằm viện | SỬA | TB |
| C8 | STIKO ≥60 tuổi, bệnh nền thể nặng; NHS 65 và 70–79 tuổi | GIỮ | Thấp |
| C9 | WHO 2025: tuổi đích từ 50 do mỗi nước chọn; 2 liều; tiêm cùng vắc xin khác được | GIỮ | TB |
| C10 | CDC: bệnh cấp vừa/nặng là thận trọng; nằm viện là cơ hội tiêm | GIỮ | Cao |
| C12 | Không tiêm khi đang có đợt zona cấp | GIỮ | Thấp–TB |
| C13 | Chống đông: kim ≤23G, ép ≥2 phút; không có hướng dẫn riêng cho kháng tiểu cầu kép | GIỮ | TB |
| C14 | Không tìm thấy nghiên cứu về RZV tiêm trong hoặc ngay sau HCMVC | GIỮ | Cao |
| C15 | IAMI (HR 0,72; NNT ≈ 52/12 tháng) và VIP-ACS (WR 1,02, NS): vắc xin cúm, gián tiếp | SỬA | Thấp (hiệu quả), TB (tiền lệ) |
| C16 | S1: VE 97,0% (bệnh mạch vành) và 91,2% (ĐTĐ), hậu kiểm; NNT ≈ 32 và 33 trong khoảng 3,7 năm; nhóm 50–59 tuổi NNT ≈ 42 trong khoảng 3,2 năm | SỬA | TB–cao |
| C17 | S1 an toàn: SAE, tử vong, pIMD tương đương giả dược ở người bệnh mạch vành và ĐTĐ | GIỮ | TB |
| C18 | S2: VE 79,8% (năm 5,6–11,4); nhóm 50–59 tuổi 86,7%, không phải cao nhất | SỬA | TB |
| C19 | Mbinta 2026: VE đời thực ở người ĐTĐ 66,6%, phân nhóm thăm dò | SỬA | TB |
| C20 | Người Đông Á chiếm 13,7–14,9% theo từng thử nghiệm; không có Việt Nam; một sản phẩm, GSK tài trợ | GIỮ | TB |
| C21 | S3: zona tăng đột quỵ (IRR 1,61, tuần 1–3) và bệnh mạch vành (RR 1,12); dữ liệu về bệnh | GIỮ | TB |
| C22 | S4: so với ZVL, RMTL 0,91; quan sát; đột quỵ và STEMI không có ý nghĩa thống kê | GIỮ | Thấp |
| C23 | Chưa có RCT hoàn tất về kết cục tim mạch; 2 RCT đang tiến hành | SỬA | Cao |
| C24 | Phản ứng: Cochrane RR 2,23 và 6,89 (RCT) so với WHO RR 1,17 và 2,75 (hậu mãi) | SỬA | TB |
| C25 | [tên thương mại RZV] cấp phép 15/05/2024 theo báo Vietnamnet; chưa đối chiếu Cục Quản lý Dược | SỬA | TB |
| C26 | QĐ 5481, 2187, 2248 và Hội Nội tiết: không thấy khuyến cáo zona | GIỮ | Cao |
| C28 | Không thuộc Tiêm chủng mở rộng (TT 10/2024); chưa thấy BHYT chi trả; giá khoảng 3,7–3,9 triệu/mũi (nguồn có xung đột lợi ích) | SỬA | Cao |

Không đưa vào câu trả lời: BẪY DEMO, C11, C27 (LOẠI).

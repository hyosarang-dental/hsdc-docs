---
band_title: 비급여 수가표
band_intro: 건강보험이 적용되지 않는 진료의 기준가입니다. 진료 내용, 재료, 난이도에 따라 달라질 수 있어 정확한 비용은 진료 상담 때 알려 드립니다.
band_meta: 2026년 4월 20일 기준
fee_note_style: tag
fee_categories:
  - {id: implant, label: 임플란트, csv: Noninsured-Implant.csv}
  - {id: prosthetic, label: 보철, csv: Noninsured-Prosthetic.csv}
  - {id: conservative, label: 보존, csv: Noninsured-Conservative.csv}
  - {id: denture, label: 틀니, csv: Noninsured-Denture.csv}
  - {id: pediatric, label: 소아, csv: Noninsured-Pediatric.csv}
  - {id: orthodontic, label: 교정, csv: Noninsured-Orthodontic.csv}
  - {id: other, label: 기타, csv: Noninsured-Other.csv}
  - {id: cosmetic, label: 미용, csv: Noninsured-Cosmetic-Taxable.csv, side: 부가세 10% 포함, hide_notes: true}
---

<div class="page-fees" markdown>

{{ fee_sections }}

<p class="sg-note">미용 항목은 부가세 10%가 포함된 금액입니다. 라미네이트는 미용 목적이 아닌 경우 부가세가 붙지 않습니다.</p>

</div>

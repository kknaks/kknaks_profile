// form.json 과 같은 내용(file:// 에선 fetch 가 안 돼 스크립트로 싣는다)
window.QV2_FORM = {
 "_source": {
  "form": "KOS DEMO 지점 공개 읽기 visitor/open/v1/queries/get-visitor-questionnaire · 받은 날 2026-12-09 · 남긴 키 = 쪽 title·translsMap / 질문 questionId·title·sequence·translsMap / 선택지 answerId·title·inputType·isSubText·subText·translsMap",
  "agreements": "개인정보 = KOS DEMO get-questionnaire-agreements(2026-12-09 · 이 응답엔 1개뿐) · 마케팅 = KOS HAR 처방전상세.har 문진 제출 읽기 응답의 약관(title·required·type·translsMap 만) — design-feedback F10"
 },
 "pages": [
  {
   "title": "연락 및 방문 정보 >> 예약 확인과 진료 안내 연락에 사용돼요.",
   "translsMap": {
    "title": {
     "translation": {
      "ko": "연락 및 방문 정보 >> 예약 확인과 진료 안내 연락에 사용돼요.",
      "ja": "連絡先と受診区分 >> 予約確認とご案内のご連絡に使用します。",
      "zh-Hans": "联系方式与就诊类型 >> 用于预约确认与就诊通知。",
      "zh-Hant": "聯絡方式與就診類型 >> 用於預約確認與就診通知。",
      "en": "Contact & Visit Details >> Used for appointment confirmation and clinic notices.",
      "id": "Kontak & Jenis Kunjungan >> Digunakan untuk konfirmasi janji temu dan pemberitahuan klinik."
     }
    }
   },
   "questions": [
    {
     "questionId": "6",
     "title": "이메일",
     "sequence": 6,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "이메일",
        "ja": "メール",
        "zh-Hans": "电子邮件",
        "zh-Hant": "電子郵件",
        "en": "Email",
        "id": "Email"
       }
      }
     },
     "answers": [
      {
       "answerId": "1",
       "title": "",
       "inputType": "INPUT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {}
      }
     ]
    },
    {
     "questionId": "7",
     "title": "사용 중인 메신저 (복수 선택 가능)",
     "sequence": 7,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "사용 중인 메신저 (복수 선택 가능)",
        "ja": "ご利用中のメッセンジャー（複数可）",
        "zh-Hans": "常用的通讯软件（可多选）",
        "zh-Hant": "常用的通訊軟體（可多選）",
        "en": "Messaging apps you use (select all)",
        "id": "Aplikasi pesan yang Anda gunakan (pilih semua)"
       }
      }
     },
     "answers": [
      {
       "answerId": "2",
       "title": "없음",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "없음",
          "ja": "なし",
          "zh-Hans": "无",
          "zh-Hant": "無",
          "en": "None",
          "id": "Tidak ada"
         }
        }
       }
      },
      {
       "answerId": "3",
       "title": "카카오톡",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "카카오톡",
          "ja": "KakaoTalk",
          "zh-Hans": "KakaoTalk",
          "zh-Hant": "KakaoTalk",
          "en": "KakaoTalk",
          "id": "KakaoTalk"
         }
        }
       }
      },
      {
       "answerId": "4",
       "title": "라인",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "라인 ID를 기재해주세요",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "라인",
          "ja": "LINE",
          "zh-Hans": "LINE",
          "zh-Hant": "LINE",
          "en": "LINE",
          "id": "LINE"
         }
        },
        "subText": {
         "translation": {
          "ko": "라인 ID를 기재해주세요",
          "ja": "LINE IDをご記入ください",
          "zh-Hans": "请填写您的LINE ID",
          "zh-Hant": "請填寫您的LINE ID",
          "en": "Please enter your LINE ID",
          "id": "Silakan masukkan ID LINE Anda"
         }
        }
       }
      },
      {
       "answerId": "5",
       "title": "위챗",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "위챗 ID를 기재해주세요",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "위챗",
          "ja": "WeChat",
          "zh-Hans": "微信",
          "zh-Hant": "微信",
          "en": "WeChat",
          "id": "WeChat"
         }
        },
        "subText": {
         "translation": {
          "ko": "위챗 ID를 기재해주세요",
          "ja": "WeChat IDをご記入ください",
          "zh-Hans": "请填写您的微信号",
          "zh-Hant": "請填寫您的微信帳號",
          "en": "Please enter your WeChat ID",
          "id": "Silakan masukkan ID WeChat Anda"
         }
        }
       }
      },
      {
       "answerId": "6",
       "title": "왓츠앱",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "왓츠앱",
          "ja": "WhatsApp",
          "zh-Hans": "WhatsApp",
          "zh-Hant": "WhatsApp",
          "en": "WhatsApp",
          "id": "WhatsApp"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "8",
     "title": "방문 유형",
     "sequence": 8,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "방문 유형",
        "ja": "受診区分",
        "zh-Hans": "就诊类型",
        "zh-Hant": "就診類型",
        "en": "Visit type",
        "id": "Jenis kunjungan"
       }
      }
     },
     "answers": [
      {
       "answerId": "7",
       "title": "초진",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "초진",
          "ja": "初診",
          "zh-Hans": "初诊",
          "zh-Hant": "初診",
          "en": "First visit",
          "id": "Kunjungan pertama"
         }
        }
       }
      },
      {
       "answerId": "8",
       "title": "재진",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "재진",
          "ja": "再診",
          "zh-Hans": "复诊",
          "zh-Hant": "複診",
          "en": "Returning",
          "id": "Kunjungan ulang"
         }
        }
       }
      }
     ]
    }
   ]
  },
  {
   "title": "시술 정보 >> 원하시는 시술과 예산, 과거 시술 경험을 알려주세요.\n고객님께 맞는 상담을 준비하는 데 도움이 돼요.",
   "translsMap": {
    "title": {
     "translation": {
      "ko": "시술 정보 >> 원하시는 시술과 예산, 과거 시술 경험을 알려주세요.\n고객님께 맞는 상담을 준비하는 데 도움이 돼요.",
      "ja": "施術情報 >> ご希望の施術・ご予算・過去の施術歴を教えてください。\n最適なカウンセリングをご用意するための参考になります。",
      "zh-Hans": "项目信息 >> 请告知您希望的项目、预算及既往项目经历。\n这有助于我们为您准备合适的咨询。",
      "zh-Hant": "項目資訊 >> 請告知您希望的項目、預算及既往項目經歷。\n這有助於我們為您準備合適的諮詢。",
      "en": "Treatment Information >> Please tell us the treatments you would like, your budget, and your past procedures.\nIt helps us prepare the right consultation for you.",
      "id": "Informasi Perawatan >> Beri tahu kami perawatan yang Anda inginkan, anggaran, dan riwayat perawatan Anda.\nIni membantu kami menyiapkan konsultasi yang tepat."
     }
    }
   },
   "questions": [
    {
     "questionId": "9",
     "title": "원하시는 시술 (복수 선택 가능)",
     "sequence": 9,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "원하시는 시술 (복수 선택 가능)",
        "ja": "ご希望の施術（複数可）",
        "zh-Hans": "希望的项目（可多选）",
        "zh-Hant": "希望的項目（可多選）",
        "en": "Treatments you’d like (select all)",
        "id": "Perawatan yang diinginkan (pilih semua)"
       }
      }
     },
     "answers": [
      {
       "answerId": "9",
       "title": "보톡스",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "보톡스",
          "ja": "ボトックス",
          "zh-Hans": "肉毒素",
          "zh-Hant": "肉毒桿菌",
          "en": "Botox",
          "id": "Botox"
         }
        }
       }
      },
      {
       "answerId": "10",
       "title": "리프팅",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "리프팅",
          "ja": "リフト",
          "zh-Hans": "提升",
          "zh-Hant": "提升",
          "en": "Lifting",
          "id": "Pengencangan"
         }
        }
       }
      },
      {
       "answerId": "11",
       "title": "필러",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "필러",
          "ja": "フィラー",
          "zh-Hans": "填充",
          "zh-Hant": "填充",
          "en": "Filler",
          "id": "Filler"
         }
        }
       }
      },
      {
       "answerId": "12",
       "title": "레이저",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "레이저",
          "ja": "レーザー",
          "zh-Hans": "激光",
          "zh-Hant": "雷射",
          "en": "Laser",
          "id": "Laser"
         }
        }
       }
      },
      {
       "answerId": "13",
       "title": "피부관리",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "피부관리",
          "ja": "スキンケア",
          "zh-Hans": "皮肤管理",
          "zh-Hant": "皮膚管理",
          "en": "Skincare",
          "id": "Perawatan kulit"
         }
        }
       }
      },
      {
       "answerId": "14",
       "title": "기타",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "기타 (직접 입력)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "기타",
          "ja": "その他",
          "zh-Hans": "其他",
          "zh-Hant": "其他",
          "en": "Other",
          "id": "Lainnya"
         }
        },
        "subText": {
         "translation": {
          "ko": "기타 (직접 입력)",
          "ja": "その他（入力）",
          "zh-Hans": "其他（请填写）",
          "zh-Hant": "其他（請填寫）",
          "en": "Other (please specify)",
          "id": "Lainnya (mohon sebutkan)"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "10",
     "title": "대략적인 시술 예산",
     "sequence": 10,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "대략적인 시술 예산",
        "ja": "おおよその施術予算",
        "zh-Hans": "大致项目预算",
        "zh-Hant": "大致項目預算",
        "en": "Approximate treatment budget",
        "id": "Perkiraan anggaran perawatan"
       }
      }
     },
     "answers": [
      {
       "answerId": "15",
       "title": "50만원 미만",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "50만원 미만",
          "ja": "50万ウォン未満",
          "zh-Hans": "50万韩元以下",
          "zh-Hant": "50萬韓元以下",
          "en": "Under ₩500K",
          "id": "Di bawah ₩500rb"
         }
        }
       }
      },
      {
       "answerId": "16",
       "title": "50~100만원",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "50~100만원",
          "ja": "50~100万ウォン",
          "zh-Hans": "50~100万韩元",
          "zh-Hant": "50~100萬韓元",
          "en": "₩500K–1M",
          "id": "₩500rb–1jt"
         }
        }
       }
      },
      {
       "answerId": "17",
       "title": "100~200만원",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "100~200만원",
          "ja": "100~200万ウォン",
          "zh-Hans": "100~200万韩元",
          "zh-Hant": "100~200萬韓元",
          "en": "₩1M–2M",
          "id": "₩1jt–2jt"
         }
        }
       }
      },
      {
       "answerId": "18",
       "title": "200만원 이상",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "200만원 이상",
          "ja": "200万ウォン以上",
          "zh-Hans": "200万韩元以上",
          "zh-Hant": "200萬韓元以上",
          "en": "Over ₩2M",
          "id": "Di atas ₩2jt"
         }
        }
       }
      },
      {
       "answerId": "19",
       "title": "기타",
       "inputType": "SELECT_BOX",
       "isSubText": true,
       "subText": "기타 (직접 입력)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "기타",
          "ja": "その他",
          "zh-Hans": "其他",
          "zh-Hant": "其他",
          "en": "Other",
          "id": "Lainnya"
         }
        },
        "subText": {
         "translation": {
          "ko": "기타 (직접 입력)",
          "ja": "その他（入力）",
          "zh-Hans": "其他（请填写）",
          "zh-Hant": "其他（請填寫）",
          "en": "Other (please specify)",
          "id": "Lainnya (mohon sebutkan)"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "11",
     "title": "과거 시술력 (복수 선택 가능)",
     "sequence": 11,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "과거 시술력 (복수 선택 가능)",
        "ja": "過去の施術歴（複数可）",
        "zh-Hans": "既往项目经历（可多选）",
        "zh-Hant": "既往項目經歷（可多選）",
        "en": "Past procedures (select all)",
        "id": "Riwayat perawatan (pilih semua)"
       }
      }
     },
     "answers": [
      {
       "answerId": "20",
       "title": "없음",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "없음",
          "ja": "なし",
          "zh-Hans": "无",
          "zh-Hant": "無",
          "en": "None",
          "id": "Tidak ada"
         }
        }
       }
      },
      {
       "answerId": "21",
       "title": "6개월 내 시술",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "상세 내용 (선택)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "6개월 내 시술",
          "ja": "6ヶ月以内の施術",
          "zh-Hans": "6个月内做过项目",
          "zh-Hant": "6個月內做過項目",
          "en": "Procedure within 6 months",
          "id": "Perawatan dalam 6 bulan"
         }
        },
        "subText": {
         "translation": {
          "ko": "상세 내용 (선택)",
          "ja": "詳細（任意）",
          "zh-Hans": "详细内容（选填）",
          "zh-Hant": "詳細內容（選填）",
          "en": "Details (optional)",
          "id": "Detail (opsional)"
         }
        }
       }
      },
      {
       "answerId": "22",
       "title": "필러 시술",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "상세 내용 (선택)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "필러 시술",
          "ja": "フィラー施術",
          "zh-Hans": "填充项目",
          "zh-Hant": "填充項目",
          "en": "Filler",
          "id": "Filler"
         }
        },
        "subText": {
         "translation": {
          "ko": "상세 내용 (선택)",
          "ja": "詳細（任意）",
          "zh-Hans": "详细内容（选填）",
          "zh-Hant": "詳細內容（選填）",
          "en": "Details (optional)",
          "id": "Detail (opsional)"
         }
        }
       }
      },
      {
       "answerId": "23",
       "title": "안면 수술",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "상세 내용 (선택)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "안면 수술",
          "ja": "顔の手術",
          "zh-Hans": "面部手术",
          "zh-Hant": "面部手術",
          "en": "Facial surgery",
          "id": "Operasi wajah"
         }
        },
        "subText": {
         "translation": {
          "ko": "상세 내용 (선택)",
          "ja": "詳細（任意）",
          "zh-Hans": "详细内容（选填）",
          "zh-Hant": "詳細內容（選填）",
          "en": "Details (optional)",
          "id": "Detail (opsional)"
         }
        }
       }
      },
      {
       "answerId": "24",
       "title": "기타",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "상세 내용 (선택)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "기타",
          "ja": "その他",
          "zh-Hans": "其他",
          "zh-Hant": "其他",
          "en": "Other",
          "id": "Lainnya"
         }
        },
        "subText": {
         "translation": {
          "ko": "상세 내용 (선택)",
          "ja": "詳細（任意）",
          "zh-Hans": "详细内容（选填）",
          "zh-Hant": "詳細內容（選填）",
          "en": "Details (optional)",
          "id": "Detail (opsional)"
         }
        }
       }
      }
     ]
    }
   ]
  },
  {
   "title": "건강 정보 >> 안전한 시술을 위해 건강 상태를 자세히 알려주세요.\n부작용과 금기 사항을 확인하는 데 사용돼요.",
   "translsMap": {
    "title": {
     "translation": {
      "ko": "건강 정보 >> 안전한 시술을 위해 건강 상태를 자세히 알려주세요.\n부작용과 금기 사항을 확인하는 데 사용돼요.",
      "ja": "健康情報 >> 安全な施術のため、健康状態を詳しく教えてください。\n副作用や禁忌事項の確認に使用します。",
      "zh-Hans": "健康信息 >> 为了疗程安全，请详细告知您的健康状况。\n这将用于确认副作用与禁忌事项。",
      "zh-Hant": "健康資訊 >> 為了療程安全，請詳細告知您的健康狀況。\n這將用於確認副作用與禁忌事項。",
      "en": "Health Information >> For safe treatment, please tell us about your health in detail.\nIt is used to check for side effects and contraindications.",
      "id": "Informasi Kesehatan >> Demi perawatan yang aman, mohon beri tahu kondisi kesehatan Anda secara rinci.\nInformasi ini digunakan untuk memeriksa efek samping dan kontraindikasi."
     }
    }
   },
   "questions": [
    {
     "questionId": "12",
     "title": "질환",
     "sequence": 12,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "질환",
        "ja": "疾患",
        "zh-Hans": "疾病",
        "zh-Hant": "疾病",
        "en": "Medical conditions",
        "id": "Penyakit"
       }
      }
     },
     "answers": [
      {
       "answerId": "25",
       "title": "없음",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "없음",
          "ja": "なし",
          "zh-Hans": "无",
          "zh-Hant": "無",
          "en": "None",
          "id": "Tidak ada"
         }
        }
       }
      },
      {
       "answerId": "26",
       "title": "고혈압",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "고혈압",
          "ja": "高血圧",
          "zh-Hans": "高血压",
          "zh-Hant": "高血壓",
          "en": "Hypertension",
          "id": "Hipertensi"
         }
        }
       }
      },
      {
       "answerId": "27",
       "title": "저혈압",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "저혈압",
          "ja": "低血圧",
          "zh-Hans": "低血压",
          "zh-Hant": "低血壓",
          "en": "Hypotension",
          "id": "Hipotensi"
         }
        }
       }
      },
      {
       "answerId": "28",
       "title": "당뇨",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "당뇨",
          "ja": "糖尿病",
          "zh-Hans": "糖尿病",
          "zh-Hant": "糖尿病",
          "en": "Diabetes",
          "id": "Diabetes"
         }
        }
       }
      },
      {
       "answerId": "29",
       "title": "심장질환",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "심장질환",
          "ja": "心疾患",
          "zh-Hans": "心脏病",
          "zh-Hant": "心臟病",
          "en": "Heart disease",
          "id": "Penyakit jantung"
         }
        }
       }
      },
      {
       "answerId": "30",
       "title": "갑상선 질환",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "갑상선 질환",
          "ja": "甲状腺疾患",
          "zh-Hans": "甲状腺疾病",
          "zh-Hant": "甲狀腺疾病",
          "en": "Thyroid disorder",
          "id": "Gangguan tiroid"
         }
        }
       }
      },
      {
       "answerId": "31",
       "title": "간질환",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "간질환",
          "ja": "肝疾患",
          "zh-Hans": "肝病",
          "zh-Hant": "肝病",
          "en": "Liver disease",
          "id": "Penyakit hati"
         }
        }
       }
      },
      {
       "answerId": "32",
       "title": "자가면역질환",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "자가면역질환",
          "ja": "自己免疫疾患",
          "zh-Hans": "自身免疫疾病",
          "zh-Hant": "自體免疫疾病",
          "en": "Autoimmune disease",
          "id": "Penyakit autoimun"
         }
        }
       }
      },
      {
       "answerId": "33",
       "title": "기타",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "기타 (직접 입력)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "기타",
          "ja": "その他",
          "zh-Hans": "其他",
          "zh-Hant": "其他",
          "en": "Other",
          "id": "Lainnya"
         }
        },
        "subText": {
         "translation": {
          "ko": "기타 (직접 입력)",
          "ja": "その他（入力）",
          "zh-Hans": "其他（请填写）",
          "zh-Hant": "其他（請填寫）",
          "en": "Other (please specify)",
          "id": "Lainnya (mohon sebutkan)"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "13",
     "title": "복용 약물",
     "sequence": 13,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "복용 약물",
        "ja": "服用中の薬",
        "zh-Hans": "服用药物",
        "zh-Hant": "服用藥物",
        "en": "Medications",
        "id": "Obat yang dikonsumsi"
       }
      }
     },
     "answers": [
      {
       "answerId": "34",
       "title": "없음",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "없음",
          "ja": "なし",
          "zh-Hans": "无",
          "zh-Hant": "無",
          "en": "None",
          "id": "Tidak ada"
         }
        }
       }
      },
      {
       "answerId": "35",
       "title": "항혈전제/항응고제",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "항혈전제/항응고제",
          "ja": "抗血栓薬・抗凝固薬",
          "zh-Hans": "抗血栓/抗凝药",
          "zh-Hant": "抗血栓/抗凝血劑",
          "en": "Antiplatelet/anticoagulant",
          "id": "Antiplatelet/antikoagulan"
         }
        }
       }
      },
      {
       "answerId": "36",
       "title": "스테로이드",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "스테로이드",
          "ja": "ステロイド",
          "zh-Hans": "类固醇",
          "zh-Hant": "類固醇",
          "en": "Steroids",
          "id": "Steroid"
         }
        }
       }
      },
      {
       "answerId": "37",
       "title": "고혈압/당뇨약",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "고혈압/당뇨약",
          "ja": "高血圧・糖尿病薬",
          "zh-Hans": "降压/降糖药",
          "zh-Hant": "降壓/降糖藥",
          "en": "BP/diabetes medication",
          "id": "Obat tekanan darah/diabetes"
         }
        }
       }
      },
      {
       "answerId": "38",
       "title": "진통제",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "진통제",
          "ja": "鎮痛剤",
          "zh-Hans": "止痛药",
          "zh-Hant": "止痛藥",
          "en": "Painkillers",
          "id": "Pereda nyeri"
         }
        }
       }
      },
      {
       "answerId": "39",
       "title": "항생제",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "항생제",
          "ja": "抗生物質",
          "zh-Hans": "抗生素",
          "zh-Hant": "抗生素",
          "en": "Antibiotics",
          "id": "Antibiotik"
         }
        }
       }
      },
      {
       "answerId": "40",
       "title": "여드름약",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "여드름약",
          "ja": "ニキビ薬",
          "zh-Hans": "痤疮药",
          "zh-Hant": "痘痘藥",
          "en": "Acne medication",
          "id": "Obat jerawat"
         }
        }
       }
      },
      {
       "answerId": "41",
       "title": "기타",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "기타 (직접 입력)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "기타",
          "ja": "その他",
          "zh-Hans": "其他",
          "zh-Hant": "其他",
          "en": "Other",
          "id": "Lainnya"
         }
        },
        "subText": {
         "translation": {
          "ko": "기타 (직접 입력)",
          "ja": "その他（入力）",
          "zh-Hans": "其他（请填写）",
          "zh-Hant": "其他（請填寫）",
          "en": "Other (please specify)",
          "id": "Lainnya (mohon sebutkan)"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "14",
     "title": "알레르기",
     "sequence": 14,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "알레르기",
        "ja": "アレルギー",
        "zh-Hans": "过敏",
        "zh-Hant": "過敏",
        "en": "Allergies",
        "id": "Alergi"
       }
      }
     },
     "answers": [
      {
       "answerId": "42",
       "title": "없음",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "없음",
          "ja": "なし",
          "zh-Hans": "无",
          "zh-Hant": "無",
          "en": "None",
          "id": "Tidak ada"
         }
        }
       }
      },
      {
       "answerId": "43",
       "title": "금속",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "금속",
          "ja": "金属",
          "zh-Hans": "金属",
          "zh-Hant": "金屬",
          "en": "Metal",
          "id": "Logam"
         }
        }
       }
      },
      {
       "answerId": "44",
       "title": "국소마취제",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "국소마취제",
          "ja": "局所麻酔薬",
          "zh-Hans": "局部麻醉剂",
          "zh-Hant": "局部麻醉劑",
          "en": "Local anesthetic",
          "id": "Anestesi lokal"
         }
        }
       }
      },
      {
       "answerId": "45",
       "title": "항생제",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "항생제",
          "ja": "抗生物質",
          "zh-Hans": "抗生素",
          "zh-Hant": "抗生素",
          "en": "Antibiotics",
          "id": "Antibiotik"
         }
        }
       }
      },
      {
       "answerId": "46",
       "title": "알콜/소독제",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "알콜/소독제",
          "ja": "アルコール・消毒薬",
          "zh-Hans": "酒精/消毒剂",
          "zh-Hant": "酒精/消毒劑",
          "en": "Alcohol/antiseptic",
          "id": "Alkohol/antiseptik"
         }
        }
       }
      },
      {
       "answerId": "47",
       "title": "기타",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "기타 (직접 입력)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "기타",
          "ja": "その他",
          "zh-Hans": "其他",
          "zh-Hant": "其他",
          "en": "Other",
          "id": "Lainnya"
         }
        },
        "subText": {
         "translation": {
          "ko": "기타 (직접 입력)",
          "ja": "その他（入力）",
          "zh-Hans": "其他（请填写）",
          "zh-Hant": "其他（請填寫）",
          "en": "Other (please specify)",
          "id": "Lainnya (mohon sebutkan)"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "15",
     "title": "임신 / 수유 중이신가요?",
     "sequence": 15,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "임신 / 수유 중이신가요?",
        "ja": "妊娠中・授乳中ですか？",
        "zh-Hans": "是否处于妊娠/哺乳期？",
        "zh-Hant": "是否處於妊娠/哺乳期？",
        "en": "Are you pregnant or nursing?",
        "id": "Apakah Anda sedang hamil atau menyusui?"
       }
      }
     },
     "answers": [
      {
       "answerId": "48",
       "title": "예",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "예",
          "ja": "はい",
          "zh-Hans": "是",
          "zh-Hant": "是",
          "en": "Yes",
          "id": "Ya"
         }
        }
       }
      },
      {
       "answerId": "49",
       "title": "아니오",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "아니오",
          "ja": "いいえ",
          "zh-Hans": "否",
          "zh-Hant": "否",
          "en": "No",
          "id": "Tidak"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "16",
     "title": "켈로이드 체질이신가요?",
     "sequence": 16,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "켈로이드 체질이신가요?",
        "ja": "ケロイド体質ですか？",
        "zh-Hans": "是否为瘢痕体质？",
        "zh-Hant": "是否為瘢痕體質？",
        "en": "Are you keloid-prone?",
        "id": "Apakah Anda mudah keloid?"
       }
      }
     },
     "answers": [
      {
       "answerId": "50",
       "title": "예",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "예",
          "ja": "はい",
          "zh-Hans": "是",
          "zh-Hant": "是",
          "en": "Yes",
          "id": "Ya"
         }
        }
       }
      },
      {
       "answerId": "51",
       "title": "아니오",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "아니오",
          "ja": "いいえ",
          "zh-Hans": "否",
          "zh-Hant": "否",
          "en": "No",
          "id": "Tidak"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "17",
     "title": "신체 내 금속장치",
     "sequence": 17,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "신체 내 금속장치",
        "ja": "体内の金属装置",
        "zh-Hans": "体内金属装置",
        "zh-Hant": "體內金屬裝置",
        "en": "Metal devices in body",
        "id": "Perangkat logam dalam tubuh"
       }
      }
     },
     "answers": [
      {
       "answerId": "52",
       "title": "없음",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "없음",
          "ja": "なし",
          "zh-Hans": "无",
          "zh-Hant": "無",
          "en": "None",
          "id": "Tidak ada"
         }
        }
       }
      },
      {
       "answerId": "53",
       "title": "인공심박동기",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "인공심박동기",
          "ja": "ペースメーカー",
          "zh-Hans": "心脏起搏器",
          "zh-Hant": "心臟節律器",
          "en": "Pacemaker",
          "id": "Alat pacu jantung"
         }
        }
       }
      },
      {
       "answerId": "54",
       "title": "금속핀/철심",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "금속핀/철심",
          "ja": "金属ピン・プレート",
          "zh-Hans": "金属钉/钢板",
          "zh-Hant": "金屬釘/鋼板",
          "en": "Metal pin/plate",
          "id": "Pin/pelat logam"
         }
        }
       }
      },
      {
       "answerId": "55",
       "title": "치아 임플란트",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "치아 임플란트",
          "ja": "歯科インプラント",
          "zh-Hans": "牙种植体",
          "zh-Hant": "牙齒植體",
          "en": "Dental implant",
          "id": "Implan gigi"
         }
        }
       }
      },
      {
       "answerId": "56",
       "title": "치아 교정장치",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "치아 교정장치",
          "ja": "歯列矯正器具",
          "zh-Hans": "牙齿矫正器",
          "zh-Hant": "牙齒矯正器",
          "en": "Dental braces",
          "id": "Kawat gigi"
         }
        }
       }
      },
      {
       "answerId": "57",
       "title": "기타",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "기타",
          "ja": "その他",
          "zh-Hans": "其他",
          "zh-Hant": "其他",
          "en": "Other",
          "id": "Lainnya"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "18",
     "title": "지혈 장애가 있으신가요?",
     "sequence": 18,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "지혈 장애가 있으신가요?",
        "ja": "止血障害はありますか？",
        "zh-Hans": "是否有凝血障碍？",
        "zh-Hant": "是否有凝血障礙？",
        "en": "Do you have a bleeding disorder?",
        "id": "Apakah Anda memiliki gangguan pembekuan darah?"
       }
      }
     },
     "answers": [
      {
       "answerId": "58",
       "title": "예",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "예",
          "ja": "はい",
          "zh-Hans": "是",
          "zh-Hant": "是",
          "en": "Yes",
          "id": "Ya"
         }
        }
       }
      },
      {
       "answerId": "59",
       "title": "아니오",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "아니오",
          "ja": "いいえ",
          "zh-Hans": "否",
          "zh-Hant": "否",
          "en": "No",
          "id": "Tidak"
         }
        }
       }
      }
     ]
    }
   ]
  },
  {
   "title": "추가 정보 >> 원활한 상담을 위해 사용 가능한 언어와 통역 필요 여부를 알려주세요.",
   "translsMap": {
    "title": {
     "translation": {
      "ko": "추가 정보 >> 원활한 상담을 위해 사용 가능한 언어와 통역 필요 여부를 알려주세요.",
      "ja": "追加情報 >> スムーズなカウンセリングのため、お話しになれる言語と通訳の要否を教えてください。",
      "zh-Hans": "补充信息 >> 为了顺畅的咨询，请告知您可使用的语言及是否需要翻译。",
      "zh-Hant": "補充資訊 >> 為了順暢的諮詢，請告知您可使用的語言及是否需要翻譯。",
      "en": "Additional Details >> For a smooth consultation, please let us know which languages you speak and whether you need an interpreter.",
      "id": "Detail Tambahan >> Untuk kelancaran konsultasi, beri tahu kami bahasa yang Anda kuasai dan apakah Anda memerlukan penerjemah."
     }
    }
   },
   "questions": [
    {
     "questionId": "19",
     "title": "사용 가능한 언어",
     "sequence": 19,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "사용 가능한 언어",
        "ja": "お話しになれる言語",
        "zh-Hans": "可使用的语言",
        "zh-Hant": "可使用的語言",
        "en": "Languages you speak",
        "id": "Bahasa yang Anda kuasai"
       }
      }
     },
     "answers": [
      {
       "answerId": "60",
       "title": "한국어",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "한국어",
          "ja": "韓国語",
          "zh-Hans": "韩语",
          "zh-Hant": "韓語",
          "en": "Korean",
          "id": "Korea"
         }
        }
       }
      },
      {
       "answerId": "61",
       "title": "영어",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "영어",
          "ja": "英語",
          "zh-Hans": "英语",
          "zh-Hant": "英語",
          "en": "English",
          "id": "Inggris"
         }
        }
       }
      },
      {
       "answerId": "62",
       "title": "중국어(간체)",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "중국어(간체)",
          "ja": "中国語(簡体)",
          "zh-Hans": "中文(简体)",
          "zh-Hant": "中文(簡體)",
          "en": "Chinese (Simplified)",
          "id": "Mandarin (Sederhana)"
         }
        }
       }
      },
      {
       "answerId": "63",
       "title": "중국어(번체)",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "중국어(번체)",
          "ja": "中国語(繁体)",
          "zh-Hans": "中文(繁体)",
          "zh-Hant": "中文(繁體)",
          "en": "Chinese (Traditional)",
          "id": "Mandarin (Tradisional)"
         }
        }
       }
      },
      {
       "answerId": "64",
       "title": "일본어",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "일본어",
          "ja": "日本語",
          "zh-Hans": "日语",
          "zh-Hant": "日語",
          "en": "Japanese",
          "id": "Jepang"
         }
        }
       }
      },
      {
       "answerId": "65",
       "title": "태국어",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "태국어",
          "ja": "タイ語",
          "zh-Hans": "泰语",
          "zh-Hant": "泰語",
          "en": "Thai",
          "id": "Thailand"
         }
        }
       }
      },
      {
       "answerId": "66",
       "title": "인도네시아어",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "인도네시아어",
          "ja": "インドネシア語",
          "zh-Hans": "印尼语",
          "zh-Hant": "印尼語",
          "en": "Indonesian",
          "id": "Indonesia"
         }
        }
       }
      },
      {
       "answerId": "67",
       "title": "베트남어",
       "inputType": "CHECK_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "베트남어",
          "ja": "ベトナム語",
          "zh-Hans": "越南语",
          "zh-Hant": "越南語",
          "en": "Vietnamese",
          "id": "Vietnam"
         }
        }
       }
      },
      {
       "answerId": "68",
       "title": "기타",
       "inputType": "CHECK_BOX",
       "isSubText": true,
       "subText": "기타 (직접 입력)",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "기타",
          "ja": "その他",
          "zh-Hans": "其他",
          "zh-Hant": "其他",
          "en": "Other",
          "id": "Lainnya"
         }
        },
        "subText": {
         "translation": {
          "ko": "기타 (직접 입력)",
          "ja": "その他（入力）",
          "zh-Hans": "其他（请填写）",
          "zh-Hant": "其他（請填寫）",
          "en": "Other (please specify)",
          "id": "Lainnya (mohon sebutkan)"
         }
        }
       }
      }
     ]
    },
    {
     "questionId": "20",
     "title": "상담 시 통역이 필요하신가요?",
     "sequence": 20,
     "translsMap": {
      "title": {
       "translation": {
        "ko": "상담 시 통역이 필요하신가요?",
        "ja": "ご相談の際、通訳は必要ですか？",
        "zh-Hans": "咨询时是否需要翻译？",
        "zh-Hant": "諮詢時是否需要翻譯？",
        "en": "Do you need an interpreter for your consultation?",
        "id": "Apakah Anda memerlukan penerjemah saat konsultasi?"
       }
      }
     },
     "answers": [
      {
       "answerId": "69",
       "title": "예",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "예",
          "ja": "はい",
          "zh-Hans": "是",
          "zh-Hant": "是",
          "en": "Yes",
          "id": "Ya"
         }
        }
       }
      },
      {
       "answerId": "70",
       "title": "아니오",
       "inputType": "SELECT_BOX",
       "isSubText": false,
       "subText": "",
       "translsMap": {
        "title": {
         "translation": {
          "ko": "아니오",
          "ja": "いいえ",
          "zh-Hans": "否",
          "zh-Hant": "否",
          "en": "No",
          "id": "Tidak"
         }
        }
       }
      }
     ]
    }
   ]
  }
 ],
 "agreements": [
  {
   "title": "개인정보 수집 이용 동의",
   "required": true,
   "type": "PERSONAL_INFORMATION",
   "translsMap": {
    "title": {
     "translation": {
      "ja": "(必須)個人情報収集利用同意",
      "en": "Agree to the collection and use of personal information",
      "zh": "同意个人信息收集使用"
     }
    }
   }
  },
  {
   "title": "마케팅 정보 수신 동의",
   "required": false,
   "type": "ADVERTISEMENT",
   "translsMap": {
    "title": {
     "translation": {
      "ja": "マーケティング情報の受信に関する同意",
      "en": "Consent to Receive Marketing Information",
      "zh": "同意接收营销信息(同意接收行銷資訊)",
      "th": "ความยินยอมในการรับข้อมูลทางการตลาด",
      "ru": "Согласие на получение маркетинговой информации",
      "id": "Persetujuan untuk menerima informasi pemasaran"
     }
    }
   }
  }
 ]
};

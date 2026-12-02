# Reel 3 script EN + HI with the pace maths (2026-11-15). Marathi parked.
Source of the lines: the v4.4 final lines (66 lines, EN/HI/MR; saved in the session scratchpad wps44.py, windows = the pack's speech windows). The two pending wording fixes (015A Hindi 'उन्हें मोहिए', 008B English 'holding Ambika in heart' drops 'his') are NOT applied here. The v4.4.2 pack unit text is the same units (001-016B). NOTE unit 001: this v4.4 hook is shorter than the older v3 hook that the first voice tests used.
Maths: words = whitespace words (hyphen = 1; dashes and ellipses removed), window = the unit's speech window in seconds, req = words / window (project cap 3.20). 'current' = the measured SPEECH pace (pauses excluded) of my first voice tests: Narrator EN 2.43 / HI 2.40 words/s, Brahma EN 3.36 / HI 2.41; Yoganidra not generated yet. x = req / current = how much faster the voice must speak (1.00 = fits; ElevenLabs speed setting range is documented but unverified for v3; do NOT rely on more than 1.10-1.15).


## EN
| unit | speaker | line | words | window s | req w/s | x vs current voice | verdict |
|---|---|---|---|---|---|---|---|
| 001 | Narrator | Love-god Kamadeva and Rati reunite. Who could move Shiva to marry? | 11 | 4.0 | 2.75 | 1.13 | needs faster voice |
| 002 | Narrator | But Shiva wanted no wife, remaining alone in deep meditation. | 10 | 3.2 | 3.12 | 1.29 | TOO FAST: faster voice or shorter line |
| 003 | Narrator | Shiva had once rebuked Brahma for desiring a woman. Brahma remembered those words. | 13 | 4.5 | 2.89 | 1.19 | needs faster voice |
| 004 | Narrator | Even Kamadeva might fail. Brahma worried: without Shiva's marriage, how could creation continue? | 13 | 4.6 | 2.83 | 1.16 | needs faster voice |
| 005 | Narrator | Brahma remembered Yoganidra, Vishnumaya, whose lovely form could enchant Shiva. | 10 | 4.6 | 2.17 | 0.89 | fits |
| 006A | Narrator | Brahma addressed Daksha before Marichi and the sages. | 8 | 2.5 | 3.20 | 1.32 | TOO FAST: faster voice or shorter line |
| 006B | Brahma | Daksha, worship her; may she become your daughter and Shiva's wife. | 11 | 3.5 | 3.14 | 0.94 | fits |
| 007 | Narrator | Daksha agreed. He began worshipping the Goddess. | 7 | 2.9 | 2.41 | 0.99 | fits |
| 008A | Narrator | At the Ocean of Milk's northern shore, Daksha meditated, | 9 | 3.05 | 2.95 | 1.21 | TOO FAST: faster voice or shorter line |
| 008B | Narrator | holding Ambika in heart for three thousand divine years. | 9 | 3.0 | 3.00 | 1.23 | TOO FAST: faster voice or shorter line |
| 009 | Narrator | Meanwhile, Brahma went near the sacred mountain, Mandara. | 8 | 2.9 | 2.76 | 1.14 | needs faster voice |
| 010 | Narrator | With one-pointed devotion, Brahma praised Yoganidra for one hundred years. | 10 | 3.8 | 2.63 | 1.08 | tight (speed 1.1) |
| 011 | Brahma | Mother of all worlds, Universal Goddess, be gracious, Eternal One! | 10 | 3.3 | 3.03 | 0.90 | fits |
| 012A | Narrator | Then Yoganidra appeared—tall, beautiful, shining like glossy dark kajal. | 10 | 3.4 | 2.94 | 1.21 | TOO FAST: faster voice or shorter line |
| 012B | Narrator | Four-armed on her lion, she held sword and blue lotus. | 10 | 3.5 | 2.86 | 1.18 | needs faster voice |
| 013N | Narrator | Brahma bowed and praised her again. | 6 | 2.0 | 3.00 | 1.23 | TOO FAST: faster voice or shorter line |
| 013B | Brahma | Vishnumaya, I bow for the world's welfare! | 7 | 2.5 | 2.80 | 0.83 | fits |
| 014 | Yoganidra | Brahma, why praise me? Tell me your wish; your task shall be fulfilled. | 13 | 4.6 | 2.83 | - | Yoganidra: set by the new voice |
| 015A | Brahma | Shiva lives alone and wants no wife. Enchant him | 9 | 3.0 | 3.00 | 0.89 | fits |
| 015B | Brahma | so he chooses marriage for the world's welfare. | 8 | 2.6 | 3.08 | 0.92 | fits |
| 016A | Yoganidra | I shall be born as Daksha's daughter and enchant Shiva to marry me. | 13 | 4.3 | 3.02 | - | Yoganidra: set by the new voice |
| 016B | Narrator | Will Shiva accept her? | 4 | 1.7 | 2.35 | 0.97 | fits |

Per speaker totals: Narrator: 138 words in 49.6 s = 2.78 w/s; Brahma: 45 words in 14.9 s = 3.02 w/s; Yoganidra: 26 words in 8.9 s = 2.92 w/s

## HI
| unit | speaker | line | words | window s | req w/s | x vs current voice | verdict |
|---|---|---|---|---|---|---|---|
| 001 | Narrator | कामदेव और वधू रति मिल गए—शिव को कौन मनाएगा? | 10 | 4.0 | 2.50 | 1.04 | tight (speed 1.1) |
| 002 | Narrator | पर शिव पत्नी नहीं चाहते थे; वे ध्यान में रहे। | 10 | 3.2 | 3.12 | 1.30 | TOO FAST: faster voice or shorter line |
| 003 | Narrator | स्त्री की इच्छा पर शिव ने ब्रह्मा को फटकारा था। उन्हें याद था। | 13 | 4.5 | 2.89 | 1.20 | TOO FAST: faster voice or shorter line |
| 004 | Narrator | कामदेव भी विफल हो सकते थे। शिव विवाह न करें, तो सृष्टि कैसे चलेगी? | 14 | 4.6 | 3.04 | 1.27 | TOO FAST: faster voice or shorter line |
| 005 | Narrator | ब्रह्मा को योगनिद्रा विष्णुमाया याद आईं, जिनका सुंदर रूप शिव को मोहित कर सके। | 14 | 4.6 | 3.04 | 1.27 | TOO FAST: faster voice or shorter line |
| 006A | Narrator | ब्रह्मा ने मरीचि के सामने दक्ष से कहा। | 8 | 2.5 | 3.20 | 1.33 | TOO FAST: faster voice or shorter line |
| 006B | Brahma | दक्ष, उनकी आराधना करो; वे तुम्हारी पुत्री और शिव-पत्नी बनें। | 10 | 3.5 | 2.86 | 1.19 | needs faster voice |
| 007 | Narrator | दक्ष मान गए और देवी की आराधना शुरू की। | 9 | 2.9 | 3.10 | 1.29 | TOO FAST: faster voice or shorter line |
| 008A | Narrator | क्षीरसागर के उत्तरी तट पर दक्ष ने तप किया, | 9 | 3.05 | 2.95 | 1.23 | TOO FAST: faster voice or shorter line |
| 008B | Narrator | हृदय में अम्बिका बसाए तीन हज़ार दिव्य वर्ष बिताए। | 9 | 3.0 | 3.00 | 1.25 | TOO FAST: faster voice or shorter line |
| 009 | Narrator | उधर, ब्रह्मा जी पवित्र मंदर पर्वत के पास गए। | 9 | 2.9 | 3.10 | 1.29 | TOO FAST: faster voice or shorter line |
| 010 | Narrator | एकाग्र मन से ब्रह्मा ने सौ वर्ष योगनिद्रा की स्तुति की। | 11 | 3.8 | 2.89 | 1.21 | TOO FAST: faster voice or shorter line |
| 011 | Brahma | हे जगत-जननी! हे विश्वरूपा देवी! हे सनातनी, कृपा करें! | 9 | 3.3 | 2.73 | 1.13 | needs faster voice |
| 012A | Narrator | तब योगनिद्रा प्रकट हुईं—ऊँची, सुंदर, चमकते काजल जैसी तेजस्वी। | 10 | 3.4 | 2.94 | 1.23 | TOO FAST: faster voice or shorter line |
| 012B | Narrator | सिंह पर बैठी चतुर्भुजा देवी के हाथों में खड्ग-नीलकमल थे। | 10 | 3.5 | 2.86 | 1.19 | needs faster voice |
| 013N | Narrator | ब्रह्मा ने झुककर फिर स्तुति की। | 6 | 2.0 | 3.00 | 1.25 | TOO FAST: faster voice or shorter line |
| 013B | Brahma | हे विष्णुमाया, जगत-कल्याण हेतु आपको प्रणाम! | 6 | 2.5 | 2.40 | 1.00 | fits |
| 014 | Yoganidra | ब्रह्मा जी, मेरी स्तुति क्यों की? इच्छा बताइए; आपका कार्य अवश्य सिद्ध होगा। | 13 | 4.6 | 2.83 | - | Yoganidra: set by the new voice |
| 015A | Brahma | शिव अकेले हैं और पत्नी नहीं चाहते। उन्हें मोहिए | 9 | 3.0 | 3.00 | 1.24 | TOO FAST: faster voice or shorter line |
| 015B | Brahma | ताकि लोकहित में वे स्वयं विवाह करना चाहें। | 8 | 2.6 | 3.08 | 1.28 | TOO FAST: faster voice or shorter line |
| 016A | Yoganidra | मैं दक्ष की पुत्री बनकर जन्म लूँगी और शिव को मोहित करूँगी। | 12 | 4.3 | 2.79 | - | Yoganidra: set by the new voice |
| 016B | Narrator | क्या शिव उन्हें स्वीकार करेंगे? | 5 | 1.7 | 2.94 | 1.23 | TOO FAST: faster voice or shorter line |

Per speaker totals: Narrator: 147 words in 49.6 s = 2.96 w/s; Brahma: 42 words in 14.9 s = 2.82 w/s; Yoganidra: 25 words in 8.9 s = 2.81 w/s

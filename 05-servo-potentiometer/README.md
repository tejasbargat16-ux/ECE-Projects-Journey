# 05 - Servo Control with Potentiometer

![Platform](https://img.shields.io/badge/Platform-Arduino%20Uno-blue)
![Simulator](https://img.shields.io/badge/Simulator-BenchTwin%20%7C%20Wokwi-green)
![Level](https://img.shields.io/badge/Level-Intermediate-yellow)

[![Open Live 3D View in BenchTwin](https://img.shields.io/badge/%E2%96%B6%20Open%20Live%203D%20View-BenchTwin-00a88f?style=for-the-badge)](https://benchtwin.com/#view=z5VtdjxtHkvwrRN_LGKiure-P8XkAWT4sFjBsY2X7HiRhQYmUNGeKM8sZWfba-u-HiMxmczictb3n8z2cH2Spuru6uiojMzIy-dNwvdzd3gznT38a3l2uhvPhXUqDGW5_vF7jH9urwQw_DOdjbWb4x3Cemxl2V7fDuTPD9e7q-mY4_2m4vnq_3uHumxfDBzNsli_Wm-F8-GZ7tfDDBzPPXOaZr69uZeYsE4-nJ74Zzt3BlF9d3S78YIab797JHGN_-3bcXG5H776786o6v-rFi_HNcvNqvN68u5F3pvTwx2wuX90O52Ow-eC9n35690PaPPvm5Wr0xYXxMrwcX-_W6-20Y1k-LBR9S5jfcjD1Z0_uTt3nqW_Wu-91_3WTYry_4oO5nuCBgw3iBOPqJgbfhg_PzfD-creWw17Kgfz85y8-G8zwQvbs56XHvr3arH_AVnw333MxX10vh3NvkxluhvNoe0wdCxjOnzrrgnG2dzM66_1zM2xeDOdPR2ddlHFnfXpu8O6nOdtUjLfBeItbcWeqtnlTrDexWxefm2F1et7V6Xmvh_OnT51xxj03T3nV2yhP5eeGDySTbQwYckGGajbVumaiTRzxNgdTbI-m2tAwEiz-7orx3vqIkWhdNdX6YHyyvctQSxjyxjfb-Lpki8eD0YRgq8dQtrGZYls3odhcMFSsz6bY6k10uoRiO5aQTUw2VIxUW7opNnQTm66h2pJNst3Eant8_vwDjGg61S-_-frgVF_5fuJUv_zm64v56uGpJutdSfOp-nn38-Gp-v3ul-lU29GR5oCPxZHmYps_ONKjSVenJz0-UswdG54KXs7PN5PwDm-7nmhqptpYTbYhyUgzHYbQbM1yxD4b72xPxgeb0_7Yvcc---loPOcNsJrgbEliDKFizEcTkq1Bxgpn8iY0fiQthNO1ZGKwaiGxYyh7E4vtVcYqzco1k7x1SczGJ6wuR5OydV3GsjfdNpO69UFGWjVAiclRLSJjUcWGZnK2PemQp5HkDAu8ayTfPn58aCQhnjCSbx8_vpiv3oV-a2EykvEBKzlpJMXZnI7spETr8n07OTHv6uS8d-xEnrpjKA6ITbbBJeTGgQBwhmCSnKyzMcNMAOxWOZA9z6biz5g5VBoNIhuf6YqeOtsyrSgA-B124-l5gq0BwG-RQ2EaKeIKuDo814F7LsnbzKliBPBT5lCNeHuvAH4MHBIrMilYj3UGrtDZ1kwq_Heg_bgMa6mNQwnm4wuMJctN9HJqK1FGHjKVdhQlXt13J20fJF7d9yYutbb3Jj7h4Jo5DBH3Rnn21VsP0BYzdpvVUEK16YRDGecp7gSJezMfG8rsUBgjsKcmwSy8TYBegpsttnsTxZIqPE7HUSU5buwxjQKevdIAgk0JoSF7LB8jGU_5YlvA0SQedzO-01CDhQEGZ7sJ8AJ4NPKUADIYUfd4OPK4C_xWSLAc3yRiRIe3hwJLCLBbjEWcbqgwpxDExmMB8kKDlYdksYrYbSsmdHw3psZYwqdirCZe4T4UNVWXTfRccOq0S4c4GKMtWEmONnK6HkzMYvy50PA7HHNs4uWKQ0ANzdZukrMB95UICIYKRKVgI15bis38slJNSjbzPllYtqGYVGzBWA3Y2hBtiSY1W_AZNXPM22ayswXT1YZHPY8sB1tw5E1wV_GinAQeLWHzfLYhws4SNrQxLAPF2eQmxtD4UR7GY3IXp94J12pTNsXLSnrCjospRXElvdCXYDkl2c6hhtNGdIqmFEswd3yLARvFUDzG5ZELv0_e2uzBT3C32uIv4TKewGWEVzrGJX3Mb8HlzN1-HS7hnYAZQU8SB9bChEvYrulYRNJz0IhO_lGr4FIoW2gTLpOtjPd5hmVF5PXN1gNgwqYdRpIcS4gwvhB46wzMQGBikQrM0G2EpRYyiEysBpsYBgTZgstsCwy_E5Uw1NgQq0IDHwnVOrwgBXiL0PmaCZYZrCLQH02wlIc62Ocelh5bDQgKLHFfzqAyoeHKBMvcsGlwEDMqGYPgRxpQSfAmLr4weiYhUKXaXrj8OIPSAQnYqwNQRrJfb1OcUVkY5jq85oTKKsiq4Lx7VAZSo4STzsVmAWr1wuJmUFYbTMdnwctUgWkJhq4QkOyKUrjwXGdIJlpdnQFZmCt4WM0ekAVreBCQTz57dAjIcgKQTz57dLG_-PsAsuAkjwDpOxji_y0g-x6Q5R4gyx8IyP4QIP1vAmT6dYBM9_BYj-Eo4TDOITIzWN_DYvynWJQImTSdVDAGBWM9AGNQMLb7YPyDsNiIxaJY9H8MFh9_fojFfAqLjz-_2F_8fbCIDPAeFuVz_x9gMf_vYNH_djC2e2AkXI7Q6Gc0hhNoFMIa76MxKBrTARrbb0Tj_zw0CmHN9-HI1OXX4_GPiI315xeUDwWPSVPKu4DkPRfz1aM0MsdZavR1Dxx3KEr5NmGSw8s7smLyNlfF5Nh45h6pOXZvlqaOp16dnvpImkLSraCkPY5MA3gEmt-PGScreCLAxobErhFAwphGoAo0FomVHMbosXLvYQFJoDoigSECazfK5sYQaRWRvEfln1C5rIycUqPKGCXDzBYOwYsKRT7nmRx6Z0XilEyp8ma8nKJTAG58xXfArvhVqag51oDXV9GiHDIeX6mxYXoOJhsy4O8osokCmxstt9F9VV1RCdTPGuDhVfgYS2YeLIPdJrkTqpg8DY2ON9ZIGa9BkPO6ZbXCnLEgTai5_54idGWemAQPY8s28stLYJIpd3ZqApVsuwgmxh4td8PTPckQ0xAk-nRPIi06EYkKfVu3VY7VJe5YQQbd5fBd4yIzpN8wmZGnTwS06bJEpPYFPtZzQ2OyUV4UqAP4iOezYHL0IiL4gBQaAoC8PVRbKD3WAAVZXgXGQumRLESUTB-pK3bks7HrxvlYceg8-eTEmDGGdBk4g3p5hP7XlJkn9D9yJ8D_2veL_cVjCcmVGfttBmg8jf04CdKz_tx5aoL92rl9J7B_NPUJ7McT2M8z9tMh9hHGoyqxKYnM7xScDU62wcr8pEEHmwsRGE2grkn0B5EATZgspyPV8tFGiFJpQn8VyQnvFdE4UNLwDLBJpW-cMO0zFZO13ABToW075gsc6grfzEULzqPiokPc4OJSxRoAtGKaFlmyB00EaOFzmngDppqI-wXSmeC-qzPIlMQE4VEBD-bgJNaPhSotHm4UPqUgQkW1UVIPNgjEs6beONqgu1wpe8LnEBjiZRskc-KeGIoC8Spohq4mWKYuL3EWu8hd6HSmvkySHN_c6c9SF38pUA44XrhZ9Y0yytqPZxkIXyRYdohPPgGgUASbjEr0jlxjnyoX2Bt-cifp0pJVEMHRo2oFBVFmEM7lHdU3r47ZRxbG4D7hB6PcCt4laA57K4uBqhacKDSvYzizIDDBOX97Cs4hXuwvHpHrkuu_AueDMsEhnEFYfk84lyM4swRExVWjY8ZZFXAfpybeYeGVR6hGIYfUaS52iuSFaiHYpXDlEYcoETYYThQSMRCAFRXrx9A4CytISQtA0dOtJ0i1SY0zZoiTjLeofmWFcmG8Tx5cISiUM8ca0oTYFcuJQcrDEpgkAMuRKQBKm-KjhBt7qsFNSiCEMtEgsmBXKHvS_wZjE4CWysoJMdCVtggRVjxNBl1Rh8AYq3ScD3lV4LN59gKNYixezADnxa9SLNa9Doq8zqDGyh73kWMU6PF1gjNO2RvJDQn8lNAQzTELZyGd2qMZppJBw-AgJjR7-ovM5fo6odnxpsDRqsjnATb6jahQ9tyJZClJNw3WWT2EUy8qox1JV7T0D-p2YuR3Rr6tS34zRWvPEk9wkhuNPnl-lIdOhAROZkjZBql0w2mIa_Sp88uR-FBQl49CcGXNLMNFJPEv4uuPfEnOSM4e9CX5kBncz9Nxx8X-2hExCAe8oOxLhdiO2ZHUKZt2U_vBQUZ-6EiKGMgJR3I09erO1G2a-tiRxNmRTBXlRhZvNOFFRwByE3AxDeUN3J7Rbu-eA1IET8et-Rh8iTDzGE2axjrNJFCnkbwbxKCwqkgaxEIGiQG5eij7UC7UjzlE0wgdMyN5BIvoirjIQpEXK5v4dorsjohTCX1KC_rkswDDKS1ofLPnxHVKC6oEbKIhalaQOSi-S_KHImEuqAcS0sxMk1achd6rV_E8xyjgiOpVHJ1M7bB3ode1sijM1pDg1aE1jwPpTMz2biUx1VW7Fm7cmLGfNuv086N0ID-9vi8F446L_bUjs26-zrX1Iyub5Kcjm-TNpUu2uDfgIy1YrX11eubV6Znv6U9q12rWQYSl5PEATUIqy6Afoxcn5J0EFhUIuuhLDhhsyYxRhypYU8Uxo-cBQ3Q3Bj0uZsw6lEVji8mMhW4XrpBkuhs0xmj9syBE9WrGJquKFeYEoRbiHIegCHRxYaPXHo-UER0puYww5yy1Tni6VAzQWIqUOhPHzAgnDGvK1eLBEM3oNSYXOtkG4x4RIyjZZhHZUjXkBF2Kmh6fWbGQquJPwOpRTDGjb_LWyriGtNSMk4Nvjp1BEBbAJ1gkbZFBkc9CUgoi_ngeasKNcBOi__iKA6iBg7TsJvsGyx5Peuz-i0rO6_6wkFNcPSnk_AL7O6j9HzrtXyXk_Ab2dyDk5MNkDqCIk5BTJJnzk2gAuED19RNTD8zsJq435XKRC604LYnC-5QdRXTNrkNUDoACt9gffDZ8Oxt6svrx6El_Mo6u6HyggF6IB2jcngI2zVCmVCRFxhx-hJoWKGDJyrG6dp5lmpCX2ve0Iznz49glh-xlSug4YWO_jKguJSrtEoImIamIFFM4R9S0sUoVvpB9Re3lqlk1ZCFKVRO67CUmkNVWdcRJSBdzM-n7avQjPmuuJ6StM84lxpWq9KSL4pPITpsIqmMno_dRQ4jSMxe5loAv4NHJaNUuocJRCWFggkJqca-2HUlel0ROQf6lt1b43H1wea4ST_8nnKn-YvpVH8y-egz_Ev7mGv-vy75-L_wJaUKpRCwIuQ2L-mZqmmvY-kZBbcq1A0mGY6I7JcpC1ZnORY3rnl4dzAfkqk2kiey_MLUKij_h_tnvuVV0qpvy7GS6mLgsGndRM45NM5IOviX5UQoUZyDHNzVitNgwEyD6svKlJIKroC8qX4q06MTsXqgIBP6sAiXyo66EyRct3JFEKmFy1HY8kSbLLqyXK6L38CO90Uxqgl-1Tao6RF9TuoTPI_K47JZFRVHJVZatvTKZXLGKkfeoyEtUc4RjduqIiKnskFKIOM8DkD4fpxIXRNTmtdESyNN0ramQVgR5cq8Q4z3y0gTHEo6Rl6R99BTy-s9P_vLnA-h9dr8Xjrdc7C8eFzHyAfbizLP6IfbmcuOUr-x7JiEQ-FnIFPeMCzFCZdhj72jq1cmpj6AHwEyFRdl1GCP6afCQxBLQZWrHU09zocmRFGrBa-xMP2nhZYLelNdWGrymlaqLSzKR5JgqQ40Idkq1wGA8RX_Mm5T5h2Sll4tgCFPFgy4YDb77nIVJb2RprStGZSxD9ZcHwQ2j1CHZmy05DHuEqbOxHCiRk6J7oOobvUobqSJ8BXYog3lOyY5odwlyfJ_A6yWgUGOXp8Ebi3YDQjsX8LI3nahAeVFeXhLTPpQ20tTfXCppRYXNYx1FMyCJvD2gDVT8GgCdNZ5mbR8Foh3BHDLKiaJ4CKUEEAzb956L2hKlF7ahnsh2BwwiIXQYccdQOWxPOxmlurannQ5TNecZKmEulN8JU3MNfgpT7QROHo5RR_OuTs97DJQ6A0V8hshwfLV2e_PnACzjCT2CfdH55EnSYsbrcWxNc39o_xSjRADvE5WsDD1RMu8plHnRm4uIdoodCkSZ6rLQMhgqdeXOapiQG1TAYK3SsiWuMGQlKpVNmEpPm9byY2LzZ9K416tkwexulyBHfx0QUFhI5xiUwxCxU3ESBqEgsFMTHbQTK0pM36FVJJTNJawkVjMC50WloSrQQudgQZFcSSpxF0g20Q4voAosz0cQgFyUp8vPTgJrJ7npBmcpH5KDF6_CZGE7rugmSeWLElkUJLUvVQ8WAkTiFgVTJ1mndJBJOJxmahShv4IVYwz9L0V_XFITCQoMk6UKRaSUM5HTBt302tkUQX7U0lTAFBbRsRutSpcjoi9kyW66m-odYmoNltCj0g1cFW6RTS-q9HWKQnDJ0fTptwY9k9SzfI04LO_uUpFJdBRukqBR7PRJvQQUUjHsLjUrx6Fw7CcO28tP55Nd-8sfSCjdYVB9yFOEPaL3P0KafoN011k8nFA-5CzuTn3sLMo9Z8Em88aqof5chNWDiBxQIl6Wln0kcWK51C4kiu5TFEbKyBLTJF2xGibl_X0x3rPzGKqCZIFefYWH5dBUNAmjoCB1dNpuUV_hGTuLNLEkjb0kTLDdye4CGWngj6Oi03fDaRCvWRpuxAdQtw-MRrGIdsIypGcZvqHQLGlvJA-QmkjShiCE5cpmosgoKDaeoj4epaPGK6XWx5vJ2nSBDqCsrUhZRSakufrybHJV4pC5lsASHH60IgdT1K2UhO4YrYp0dXQVnS_iodHDQFfjiild2gNK0l-F1GBqUD9X2EHEZNDUrAG4Uu3FIZjaprJIoItlrahpPxNy5EhG3Br8gijBlTqacJRWpdzRnPqKHOAZwr4Sympt9fAMfuqAqIwtzcMziFDamtaCajddf-kCH9IlK-r0DG1yIollKKQpblIwUDnN9x2D9J4cOobnZtgu3-IHkJ-uty_ffP3-crv4anf1X-uXtwsUAN5drr4YzvGzw5dXK9z2b5fbl5t3q_Xi3_kDSPvm4tl2HvvPy936aOjzy7-_u1w93v14c7vc_O0v4TGvP9u-vNre3C4ut7eLr778-m9f_eWLxWLxyeKR-_jw0pP_-Ou3X_LiJ4v-MR6Tn12-_ZH___jZ9t70i83L1Zn7IVSz8MUswkd8DJNtlje3j7avN-vFJ4vRc_j7q8vV4mZ9--767KPFT8-2i2lmu7y9Xb58c7ZfAKZZLJ6sd5fLjX2xfn25PevFORnevFzZy-3l7dn8zxfLl99tLl-_ORy7Wd8-fre7udqdObM4ePR6d7m9PXumPyl9fLW93V1tng244cN-lZurq_0i8TW75Xvu2HK73Fy9_ut6uTrTjfzo48X-vz_9aeEW48K7EKcHl7oFb5fXZ7vle7NwhtflL83J49ODzS1Wa_zU9gYrWSwuXy3Oli9uzmSWcd7UjxYXnyz8R4ufDl59c7l7tXixXC032_XierlbvLteLW_XmGfe6fe7y9u1zCdbsrhzUrzwsbz8xDb6_TMHG8lnzxeyhXcv3n3Pfvjs5Zvl7qMQ4qnpFgudSi6pEexf9tnjw1fdubpbvj85jjnvLfLwjs32cKUf8MdqvVn-eOYzzwebS2v57mrx9ur79eK75W6LPxe3l2_Xz7YfBv5o-fVwvn232ZjhBdCNKAyHn1k_HbZXt_yB8nMzfL_c6d9267_v__bq8u1-guX19XA-RNugwg4f_hs)

## Aim

To control the angle of a servo motor (0 to 180 degrees) using a potentiometer, by mapping the ADC reading to a PWM-driven servo position and displaying the live angle on a 16x2 I2C LCD and Serial Monitor.

## Simulation Preview

![Wokwi Simulation — Servo Control with Potentiometer](./assets/Servo%20Control%20with%20Potentiometer.png)

[BenchTwin project report (PDF)](./assets/BenchTwin%20Project%205%20%E2%80%93%20project%20report.pdf) · [3D circuit model (GLB, 35.8 MB)](./assets/benchtwin-project-5.glb)

*Wokwi simulation showing the slide potentiometer (`A0`), micro servo (`D9`), 16x2 I2C LCD (`Servo Control` / `Angle: 119°`), and Serial Monitor output (`ADC: 679  Angle: 119`).*

## Components

| Component                  | Quantity  | Purpose                          |
| -------------------------- | --------- | -------------------------------- |
| Arduino Uno R3             | 1         | Microcontroller                  |
| SG90 micro servo           | 1         | Output actuator                  |
| 10 kΩ slide potentiometer  | 1         | Analog angle input (`A0`)        |
| 16x2 LCD with I2C backpack | 1         | Angle display (address `0x27`)   |
| Jumper wires               | As needed | Connections                      |

## System Architecture

### Block Diagram

```text
 ┌──────────────┐  analog  ┌──────────────┐  PWM (D9)  ┌──────────────┐
 │ Potentiometer├─────────►│ Arduino Uno  ├───────────►│ Servo Motor  │
 │ (A0, 0-5 V)  │          │ ADC -> map() │            │ (0 - 180°)   │
 └──────────────┘          └──────┬───────┘            └──────────────┘
                                  │ I2C (A4/A5)         ┌──────────────┐
                                  ├────────────────────►│ 16x2 LCD     │
                                  │ USB Serial          └──────────────┘
                                  ▼
                           Serial Monitor
```

### Signal Chain

```text
 Knob position -> voltage 0-5 V -> ADC 0-1023 -> map() -> 0-180° -> Servo.write() -> PWM pulse 1-2 ms every 20 ms
```

### Pin Map

| Arduino Pin | Connected To                | Mode         |
| ----------- | --------------------------- | ------------ |
| `A0`        | Potentiometer `SIG` (wiper) | `ANALOG INPUT` |
| `D9`        | Servo `PWM` signal          | `PWM OUTPUT` |
| `A4` (`SDA`) | LCD `SDA`                  | I2C data     |
| `A5` (`SCL`) | LCD `SCL`                  | I2C clock    |
| `5V`        | Pot `VCC`, Servo `V+`, LCD `VCC` | Power   |
| `GND`       | Pot `GND`, Servo `GND`, LCD `GND` | Ground |

### Software Flow

```text
 START -> setup(): attach servo to D9, init Serial and LCD ("Servo Control")
            |
            v
 loop(): raw = analogRead(A0)          (0 - 1023)
            |
            v
   angle = map(raw, 0, 1023, 0, 180)
            |
            v
   abs(angle - lastAngle) >= 1? --NO--> skip
            | YES
            v
   myServo.write(angle), update LCD and Serial
            |
            v
   delay 15 ms -> repeat
```

## Code

See [`code.ino`](./code.ino). Required libraries in [`libraries.txt`](./libraries.txt):
- `Servo` (built-in)
- `LiquidCrystal I2C`

## Working

1. Moving the potentiometer changes the voltage on `A0` between `0 V` and `5 V`.
2. The Arduino ADC converts that voltage to a value from `0` to `1023`.
3. `map(raw, 0, 1023, 0, 180)` scales the ADC reading to an angle from `0°` to `180°`.
4. `myServo.write(angle)` generates a PWM signal (`1` to `2 ms` pulse every `20 ms`) to position the servo horn.
5. The code updates the servo, LCD (`0x27`), and Serial Monitor (`9600` baud) only when `abs(angle - lastAngle) >= 1`, reducing jitter and unnecessary writes.

## Simulation

- **BenchTwin Live 3D View:** [Open interactive 3D circuit in BenchTwin](https://benchtwin.com/#view=z5VtdjxtHkvwrRN_LGKiure-P8XkAWT4sFjBsY2X7HiRhQYmUNGeKM8sZWfba-u-HiMxmczictb3n8z2cH2Spuru6uiojMzIy-dNwvdzd3gznT38a3l2uhvPhXUqDGW5_vF7jH9urwQw_DOdjbWb4x3Cemxl2V7fDuTPD9e7q-mY4_2m4vnq_3uHumxfDBzNsli_Wm-F8-GZ7tfDDBzPPXOaZr69uZeYsE4-nJ74Zzt3BlF9d3S78YIab797JHGN_-3bcXG5H776786o6v-rFi_HNcvNqvN68u5F3pvTwx2wuX90O52Ow-eC9n35690PaPPvm5Wr0xYXxMrwcX-_W6-20Y1k-LBR9S5jfcjD1Z0_uTt3nqW_Wu-91_3WTYry_4oO5nuCBgw3iBOPqJgbfhg_PzfD-creWw17Kgfz85y8-G8zwQvbs56XHvr3arH_AVnw333MxX10vh3NvkxluhvNoe0wdCxjOnzrrgnG2dzM66_1zM2xeDOdPR2ddlHFnfXpu8O6nOdtUjLfBeItbcWeqtnlTrDexWxefm2F1et7V6Xmvh_OnT51xxj03T3nV2yhP5eeGDySTbQwYckGGajbVumaiTRzxNgdTbI-m2tAwEiz-7orx3vqIkWhdNdX6YHyyvctQSxjyxjfb-Lpki8eD0YRgq8dQtrGZYls3odhcMFSsz6bY6k10uoRiO5aQTUw2VIxUW7opNnQTm66h2pJNst3Eant8_vwDjGg61S-_-frgVF_5fuJUv_zm64v56uGpJutdSfOp-nn38-Gp-v3ul-lU29GR5oCPxZHmYps_ONKjSVenJz0-UswdG54KXs7PN5PwDm-7nmhqptpYTbYhyUgzHYbQbM1yxD4b72xPxgeb0_7Yvcc---loPOcNsJrgbEliDKFizEcTkq1Bxgpn8iY0fiQthNO1ZGKwaiGxYyh7E4vtVcYqzco1k7x1SczGJ6wuR5OydV3GsjfdNpO69UFGWjVAiclRLSJjUcWGZnK2PemQp5HkDAu8ayTfPn58aCQhnjCSbx8_vpiv3oV-a2EykvEBKzlpJMXZnI7spETr8n07OTHv6uS8d-xEnrpjKA6ITbbBJeTGgQBwhmCSnKyzMcNMAOxWOZA9z6biz5g5VBoNIhuf6YqeOtsyrSgA-B124-l5gq0BwG-RQ2EaKeIKuDo814F7LsnbzKliBPBT5lCNeHuvAH4MHBIrMilYj3UGrtDZ1kwq_Heg_bgMa6mNQwnm4wuMJctN9HJqK1FGHjKVdhQlXt13J20fJF7d9yYutbb3Jj7h4Jo5DBH3Rnn21VsP0BYzdpvVUEK16YRDGecp7gSJezMfG8rsUBgjsKcmwSy8TYBegpsttnsTxZIqPE7HUSU5buwxjQKevdIAgk0JoSF7LB8jGU_5YlvA0SQedzO-01CDhQEGZ7sJ8AJ4NPKUADIYUfd4OPK4C_xWSLAc3yRiRIe3hwJLCLBbjEWcbqgwpxDExmMB8kKDlYdksYrYbSsmdHw3psZYwqdirCZe4T4UNVWXTfRccOq0S4c4GKMtWEmONnK6HkzMYvy50PA7HHNs4uWKQ0ANzdZukrMB95UICIYKRKVgI15bis38slJNSjbzPllYtqGYVGzBWA3Y2hBtiSY1W_AZNXPM22ayswXT1YZHPY8sB1tw5E1wV_GinAQeLWHzfLYhws4SNrQxLAPF2eQmxtD4UR7GY3IXp94J12pTNsXLSnrCjospRXElvdCXYDkl2c6hhtNGdIqmFEswd3yLARvFUDzG5ZELv0_e2uzBT3C32uIv4TKewGWEVzrGJX3Mb8HlzN1-HS7hnYAZQU8SB9bChEvYrulYRNJz0IhO_lGr4FIoW2gTLpOtjPd5hmVF5PXN1gNgwqYdRpIcS4gwvhB46wzMQGBikQrM0G2EpRYyiEysBpsYBgTZgstsCwy_E5Uw1NgQq0IDHwnVOrwgBXiL0PmaCZYZrCLQH02wlIc62Ocelh5bDQgKLHFfzqAyoeHKBMvcsGlwEDMqGYPgRxpQSfAmLr4weiYhUKXaXrj8OIPSAQnYqwNQRrJfb1OcUVkY5jq85oTKKsiq4Lx7VAZSo4STzsVmAWr1wuJmUFYbTMdnwctUgWkJhq4QkOyKUrjwXGdIJlpdnQFZmCt4WM0ekAVreBCQTz57dAjIcgKQTz57dLG_-PsAsuAkjwDpOxji_y0g-x6Q5R4gyx8IyP4QIP1vAmT6dYBM9_BYj-Eo4TDOITIzWN_DYvynWJQImTSdVDAGBWM9AGNQMLb7YPyDsNiIxaJY9H8MFh9_fojFfAqLjz-_2F_8fbCIDPAeFuVz_x9gMf_vYNH_djC2e2AkXI7Q6Gc0hhNoFMIa76MxKBrTARrbb0Tj_zw0CmHN9-HI1OXX4_GPiI315xeUDwWPSVPKu4DkPRfz1aM0MsdZavR1Dxx3KEr5NmGSw8s7smLyNlfF5Nh45h6pOXZvlqaOp16dnvpImkLSraCkPY5MA3gEmt-PGScreCLAxobErhFAwphGoAo0FomVHMbosXLvYQFJoDoigSECazfK5sYQaRWRvEfln1C5rIycUqPKGCXDzBYOwYsKRT7nmRx6Z0XilEyp8ma8nKJTAG58xXfArvhVqag51oDXV9GiHDIeX6mxYXoOJhsy4O8osokCmxstt9F9VV1RCdTPGuDhVfgYS2YeLIPdJrkTqpg8DY2ON9ZIGa9BkPO6ZbXCnLEgTai5_54idGWemAQPY8s28stLYJIpd3ZqApVsuwgmxh4td8PTPckQ0xAk-nRPIi06EYkKfVu3VY7VJe5YQQbd5fBd4yIzpN8wmZGnTwS06bJEpPYFPtZzQ2OyUV4UqAP4iOezYHL0IiL4gBQaAoC8PVRbKD3WAAVZXgXGQumRLESUTB-pK3bks7HrxvlYceg8-eTEmDGGdBk4g3p5hP7XlJkn9D9yJ8D_2veL_cVjCcmVGfttBmg8jf04CdKz_tx5aoL92rl9J7B_NPUJ7McT2M8z9tMh9hHGoyqxKYnM7xScDU62wcr8pEEHmwsRGE2grkn0B5EATZgspyPV8tFGiFJpQn8VyQnvFdE4UNLwDLBJpW-cMO0zFZO13ABToW075gsc6grfzEULzqPiokPc4OJSxRoAtGKaFlmyB00EaOFzmngDppqI-wXSmeC-qzPIlMQE4VEBD-bgJNaPhSotHm4UPqUgQkW1UVIPNgjEs6beONqgu1wpe8LnEBjiZRskc-KeGIoC8Spohq4mWKYuL3EWu8hd6HSmvkySHN_c6c9SF38pUA44XrhZ9Y0yytqPZxkIXyRYdohPPgGgUASbjEr0jlxjnyoX2Bt-cifp0pJVEMHRo2oFBVFmEM7lHdU3r47ZRxbG4D7hB6PcCt4laA57K4uBqhacKDSvYzizIDDBOX97Cs4hXuwvHpHrkuu_AueDMsEhnEFYfk84lyM4swRExVWjY8ZZFXAfpybeYeGVR6hGIYfUaS52iuSFaiHYpXDlEYcoETYYThQSMRCAFRXrx9A4CytISQtA0dOtJ0i1SY0zZoiTjLeofmWFcmG8Tx5cISiUM8ca0oTYFcuJQcrDEpgkAMuRKQBKm-KjhBt7qsFNSiCEMtEgsmBXKHvS_wZjE4CWysoJMdCVtggRVjxNBl1Rh8AYq3ScD3lV4LN59gKNYixezADnxa9SLNa9Doq8zqDGyh73kWMU6PF1gjNO2RvJDQn8lNAQzTELZyGd2qMZppJBw-AgJjR7-ovM5fo6odnxpsDRqsjnATb6jahQ9tyJZClJNw3WWT2EUy8qox1JV7T0D-p2YuR3Rr6tS34zRWvPEk9wkhuNPnl-lIdOhAROZkjZBql0w2mIa_Sp88uR-FBQl49CcGXNLMNFJPEv4uuPfEnOSM4e9CX5kBncz9Nxx8X-2hExCAe8oOxLhdiO2ZHUKZt2U_vBQUZ-6EiKGMgJR3I09erO1G2a-tiRxNmRTBXlRhZvNOFFRwByE3AxDeUN3J7Rbu-eA1IET8et-Rh8iTDzGE2axjrNJFCnkbwbxKCwqkgaxEIGiQG5eij7UC7UjzlE0wgdMyN5BIvoirjIQpEXK5v4dorsjohTCX1KC_rkswDDKS1ofLPnxHVKC6oEbKIhalaQOSi-S_KHImEuqAcS0sxMk1achd6rV_E8xyjgiOpVHJ1M7bB3ode1sijM1pDg1aE1jwPpTMz2biUx1VW7Fm7cmLGfNuv086N0ID-9vi8F446L_bUjs26-zrX1Iyub5Kcjm-TNpUu2uDfgIy1YrX11eubV6Znv6U9q12rWQYSl5PEATUIqy6Afoxcn5J0EFhUIuuhLDhhsyYxRhypYU8Uxo-cBQ3Q3Bj0uZsw6lEVji8mMhW4XrpBkuhs0xmj9syBE9WrGJquKFeYEoRbiHIegCHRxYaPXHo-UER0puYww5yy1Tni6VAzQWIqUOhPHzAgnDGvK1eLBEM3oNSYXOtkG4x4RIyjZZhHZUjXkBF2Kmh6fWbGQquJPwOpRTDGjb_LWyriGtNSMk4Nvjp1BEBbAJ1gkbZFBkc9CUgoi_ngeasKNcBOi__iKA6iBg7TsJvsGyx5Peuz-i0rO6_6wkFNcPSnk_AL7O6j9HzrtXyXk_Ab2dyDk5MNkDqCIk5BTJJnzk2gAuED19RNTD8zsJq435XKRC604LYnC-5QdRXTNrkNUDoACt9gffDZ8Oxt6svrx6El_Mo6u6HyggF6IB2jcngI2zVCmVCRFxhx-hJoWKGDJyrG6dp5lmpCX2ve0Iznz49glh-xlSug4YWO_jKguJSrtEoImIamIFFM4R9S0sUoVvpB9Re3lqlk1ZCFKVRO67CUmkNVWdcRJSBdzM-n7avQjPmuuJ6StM84lxpWq9KSL4pPITpsIqmMno_dRQ4jSMxe5loAv4NHJaNUuocJRCWFggkJqca-2HUlel0ROQf6lt1b43H1wea4ST_8nnKn-YvpVH8y-egz_Ev7mGv-vy75-L_wJaUKpRCwIuQ2L-mZqmmvY-kZBbcq1A0mGY6I7JcpC1ZnORY3rnl4dzAfkqk2kiey_MLUKij_h_tnvuVV0qpvy7GS6mLgsGndRM45NM5IOviX5UQoUZyDHNzVitNgwEyD6svKlJIKroC8qX4q06MTsXqgIBP6sAiXyo66EyRct3JFEKmFy1HY8kSbLLqyXK6L38CO90Uxqgl-1Tao6RF9TuoTPI_K47JZFRVHJVZatvTKZXLGKkfeoyEtUc4RjduqIiKnskFKIOM8DkD4fpxIXRNTmtdESyNN0ramQVgR5cq8Q4z3y0gTHEo6Rl6R99BTy-s9P_vLnA-h9dr8Xjrdc7C8eFzHyAfbizLP6IfbmcuOUr-x7JiEQ-FnIFPeMCzFCZdhj72jq1cmpj6AHwEyFRdl1GCP6afCQxBLQZWrHU09zocmRFGrBa-xMP2nhZYLelNdWGrymlaqLSzKR5JgqQ40Idkq1wGA8RX_Mm5T5h2Sll4tgCFPFgy4YDb77nIVJb2RprStGZSxD9ZcHwQ2j1CHZmy05DHuEqbOxHCiRk6J7oOobvUobqSJ8BXYog3lOyY5odwlyfJ_A6yWgUGOXp8Ebi3YDQjsX8LI3nahAeVFeXhLTPpQ20tTfXCppRYXNYx1FMyCJvD2gDVT8GgCdNZ5mbR8Foh3BHDLKiaJ4CKUEEAzb956L2hKlF7ahnsh2BwwiIXQYccdQOWxPOxmlurannQ5TNecZKmEulN8JU3MNfgpT7QROHo5RR_OuTs97DJQ6A0V8hshwfLV2e_PnACzjCT2CfdH55EnSYsbrcWxNc39o_xSjRADvE5WsDD1RMu8plHnRm4uIdoodCkSZ6rLQMhgqdeXOapiQG1TAYK3SsiWuMGQlKpVNmEpPm9byY2LzZ9K416tkwexulyBHfx0QUFhI5xiUwxCxU3ESBqEgsFMTHbQTK0pM36FVJJTNJawkVjMC50WloSrQQudgQZFcSSpxF0g20Q4voAosz0cQgFyUp8vPTgJrJ7npBmcpH5KDF6_CZGE7rugmSeWLElkUJLUvVQ8WAkTiFgVTJ1mndJBJOJxmahShv4IVYwz9L0V_XFITCQoMk6UKRaSUM5HTBt302tkUQX7U0lTAFBbRsRutSpcjoi9kyW66m-odYmoNltCj0g1cFW6RTS-q9HWKQnDJ0fTptwY9k9SzfI04LO_uUpFJdBRukqBR7PRJvQQUUjHsLjUrx6Fw7CcO28tP55Nd-8sfSCjdYVB9yFOEPaL3P0KafoN011k8nFA-5CzuTn3sLMo9Z8Em88aqof5chNWDiBxQIl6Wln0kcWK51C4kiu5TFEbKyBLTJF2xGibl_X0x3rPzGKqCZIFefYWH5dBUNAmjoCB1dNpuUV_hGTuLNLEkjb0kTLDdye4CGWngj6Oi03fDaRCvWRpuxAdQtw-MRrGIdsIypGcZvqHQLGlvJA-QmkjShiCE5cpmosgoKDaeoj4epaPGK6XWx5vJ2nSBDqCsrUhZRSakufrybHJV4pC5lsASHH60IgdT1K2UhO4YrYp0dXQVnS_iodHDQFfjiild2gNK0l-F1GBqUD9X2EHEZNDUrAG4Uu3FIZjaprJIoItlrahpPxNy5EhG3Br8gijBlTqacJRWpdzRnPqKHOAZwr4Sympt9fAMfuqAqIwtzcMziFDamtaCajddf-kCH9IlK-r0DG1yIollKKQpblIwUDnN9x2D9J4cOobnZtgu3-IHkJ-uty_ffP3-crv4anf1X-uXtwsUAN5drr4YzvGzw5dXK9z2b5fbl5t3q_Xi3_kDSPvm4tl2HvvPy936aOjzy7-_u1w93v14c7vc_O0v4TGvP9u-vNre3C4ut7eLr778-m9f_eWLxWLxyeKR-_jw0pP_-Ou3X_LiJ4v-MR6Tn12-_ZH___jZ9t70i83L1Zn7IVSz8MUswkd8DJNtlje3j7avN-vFJ4vRc_j7q8vV4mZ9--767KPFT8-2i2lmu7y9Xb58c7ZfAKZZLJ6sd5fLjX2xfn25PevFORnevFzZy-3l7dn8zxfLl99tLl-_ORy7Wd8-fre7udqdObM4ePR6d7m9PXumPyl9fLW93V1tng244cN-lZurq_0i8TW75Xvu2HK73Fy9_ut6uTrTjfzo48X-vz_9aeEW48K7EKcHl7oFb5fXZ7vle7NwhtflL83J49ODzS1Wa_zU9gYrWSwuXy3Oli9uzmSWcd7UjxYXnyz8R4ufDl59c7l7tXixXC032_XierlbvLteLW_XmGfe6fe7y9u1zCdbsrhzUrzwsbz8xDb6_TMHG8lnzxeyhXcv3n3Pfvjs5Zvl7qMQ4qnpFgudSi6pEexf9tnjw1fdubpbvj85jjnvLfLwjs32cKUf8MdqvVn-eOYzzwebS2v57mrx9ur79eK75W6LPxe3l2_Xz7YfBv5o-fVwvn232ZjhBdCNKAyHn1k_HbZXt_yB8nMzfL_c6d9267_v__bq8u1-guX19XA-RNugwg4f_hs)
- **Wokwi:** Circuit and code files are included directly in this folder ([`diagram.json`](./diagram.json), [`code.ino`](./code.ino), [`libraries.txt`](./libraries.txt)).
- **Starter Link:** [`wokwi-project.txt`](./wokwi-project.txt) (`https://wokwi.com/projects/new/arduino-uno`)
- **Screenshot:** [`assets/Servo Control with Potentiometer.png`](./assets/Servo%20Control%20with%20Potentiometer.png)

## Source Files

| File / Resource                                                                                  | Description                      |
| ------------------------------------------------------------------------------------------------ | -------------------------------- |
| [Live BenchTwin 3D Scene](https://benchtwin.com/#view=z5VtdjxtHkvwrRN_LGKiure-P8XkAWT4sFjBsY2X7HiRhQYmUNGeKM8sZWfba-u-HiMxmczictb3n8z2cH2Spuru6uiojMzIy-dNwvdzd3gznT38a3l2uhvPhXUqDGW5_vF7jH9urwQw_DOdjbWb4x3Cemxl2V7fDuTPD9e7q-mY4_2m4vnq_3uHumxfDBzNsli_Wm-F8-GZ7tfDDBzPPXOaZr69uZeYsE4-nJ74Zzt3BlF9d3S78YIab797JHGN_-3bcXG5H776786o6v-rFi_HNcvNqvN68u5F3pvTwx2wuX90O52Ow-eC9n35690PaPPvm5Wr0xYXxMrwcX-_W6-20Y1k-LBR9S5jfcjD1Z0_uTt3nqW_Wu-91_3WTYry_4oO5nuCBgw3iBOPqJgbfhg_PzfD-creWw17Kgfz85y8-G8zwQvbs56XHvr3arH_AVnw333MxX10vh3NvkxluhvNoe0wdCxjOnzrrgnG2dzM66_1zM2xeDOdPR2ddlHFnfXpu8O6nOdtUjLfBeItbcWeqtnlTrDexWxefm2F1et7V6Xmvh_OnT51xxj03T3nV2yhP5eeGDySTbQwYckGGajbVumaiTRzxNgdTbI-m2tAwEiz-7orx3vqIkWhdNdX6YHyyvctQSxjyxjfb-Lpki8eD0YRgq8dQtrGZYls3odhcMFSsz6bY6k10uoRiO5aQTUw2VIxUW7opNnQTm66h2pJNst3Eant8_vwDjGg61S-_-frgVF_5fuJUv_zm64v56uGpJutdSfOp-nn38-Gp-v3ul-lU29GR5oCPxZHmYps_ONKjSVenJz0-UswdG54KXs7PN5PwDm-7nmhqptpYTbYhyUgzHYbQbM1yxD4b72xPxgeb0_7Yvcc---loPOcNsJrgbEliDKFizEcTkq1Bxgpn8iY0fiQthNO1ZGKwaiGxYyh7E4vtVcYqzco1k7x1SczGJ6wuR5OydV3GsjfdNpO69UFGWjVAiclRLSJjUcWGZnK2PemQp5HkDAu8ayTfPn58aCQhnjCSbx8_vpiv3oV-a2EykvEBKzlpJMXZnI7spETr8n07OTHv6uS8d-xEnrpjKA6ITbbBJeTGgQBwhmCSnKyzMcNMAOxWOZA9z6biz5g5VBoNIhuf6YqeOtsyrSgA-B124-l5gq0BwG-RQ2EaKeIKuDo814F7LsnbzKliBPBT5lCNeHuvAH4MHBIrMilYj3UGrtDZ1kwq_Heg_bgMa6mNQwnm4wuMJctN9HJqK1FGHjKVdhQlXt13J20fJF7d9yYutbb3Jj7h4Jo5DBH3Rnn21VsP0BYzdpvVUEK16YRDGecp7gSJezMfG8rsUBgjsKcmwSy8TYBegpsttnsTxZIqPE7HUSU5buwxjQKevdIAgk0JoSF7LB8jGU_5YlvA0SQedzO-01CDhQEGZ7sJ8AJ4NPKUADIYUfd4OPK4C_xWSLAc3yRiRIe3hwJLCLBbjEWcbqgwpxDExmMB8kKDlYdksYrYbSsmdHw3psZYwqdirCZe4T4UNVWXTfRccOq0S4c4GKMtWEmONnK6HkzMYvy50PA7HHNs4uWKQ0ANzdZukrMB95UICIYKRKVgI15bis38slJNSjbzPllYtqGYVGzBWA3Y2hBtiSY1W_AZNXPM22ayswXT1YZHPY8sB1tw5E1wV_GinAQeLWHzfLYhws4SNrQxLAPF2eQmxtD4UR7GY3IXp94J12pTNsXLSnrCjospRXElvdCXYDkl2c6hhtNGdIqmFEswd3yLARvFUDzG5ZELv0_e2uzBT3C32uIv4TKewGWEVzrGJX3Mb8HlzN1-HS7hnYAZQU8SB9bChEvYrulYRNJz0IhO_lGr4FIoW2gTLpOtjPd5hmVF5PXN1gNgwqYdRpIcS4gwvhB46wzMQGBikQrM0G2EpRYyiEysBpsYBgTZgstsCwy_E5Uw1NgQq0IDHwnVOrwgBXiL0PmaCZYZrCLQH02wlIc62Ocelh5bDQgKLHFfzqAyoeHKBMvcsGlwEDMqGYPgRxpQSfAmLr4weiYhUKXaXrj8OIPSAQnYqwNQRrJfb1OcUVkY5jq85oTKKsiq4Lx7VAZSo4STzsVmAWr1wuJmUFYbTMdnwctUgWkJhq4QkOyKUrjwXGdIJlpdnQFZmCt4WM0ekAVreBCQTz57dAjIcgKQTz57dLG_-PsAsuAkjwDpOxji_y0g-x6Q5R4gyx8IyP4QIP1vAmT6dYBM9_BYj-Eo4TDOITIzWN_DYvynWJQImTSdVDAGBWM9AGNQMLb7YPyDsNiIxaJY9H8MFh9_fojFfAqLjz-_2F_8fbCIDPAeFuVz_x9gMf_vYNH_djC2e2AkXI7Q6Gc0hhNoFMIa76MxKBrTARrbb0Tj_zw0CmHN9-HI1OXX4_GPiI315xeUDwWPSVPKu4DkPRfz1aM0MsdZavR1Dxx3KEr5NmGSw8s7smLyNlfF5Nh45h6pOXZvlqaOp16dnvpImkLSraCkPY5MA3gEmt-PGScreCLAxobErhFAwphGoAo0FomVHMbosXLvYQFJoDoigSECazfK5sYQaRWRvEfln1C5rIycUqPKGCXDzBYOwYsKRT7nmRx6Z0XilEyp8ma8nKJTAG58xXfArvhVqag51oDXV9GiHDIeX6mxYXoOJhsy4O8osokCmxstt9F9VV1RCdTPGuDhVfgYS2YeLIPdJrkTqpg8DY2ON9ZIGa9BkPO6ZbXCnLEgTai5_54idGWemAQPY8s28stLYJIpd3ZqApVsuwgmxh4td8PTPckQ0xAk-nRPIi06EYkKfVu3VY7VJe5YQQbd5fBd4yIzpN8wmZGnTwS06bJEpPYFPtZzQ2OyUV4UqAP4iOezYHL0IiL4gBQaAoC8PVRbKD3WAAVZXgXGQumRLESUTB-pK3bks7HrxvlYceg8-eTEmDGGdBk4g3p5hP7XlJkn9D9yJ8D_2veL_cVjCcmVGfttBmg8jf04CdKz_tx5aoL92rl9J7B_NPUJ7McT2M8z9tMh9hHGoyqxKYnM7xScDU62wcr8pEEHmwsRGE2grkn0B5EATZgspyPV8tFGiFJpQn8VyQnvFdE4UNLwDLBJpW-cMO0zFZO13ABToW075gsc6grfzEULzqPiokPc4OJSxRoAtGKaFlmyB00EaOFzmngDppqI-wXSmeC-qzPIlMQE4VEBD-bgJNaPhSotHm4UPqUgQkW1UVIPNgjEs6beONqgu1wpe8LnEBjiZRskc-KeGIoC8Spohq4mWKYuL3EWu8hd6HSmvkySHN_c6c9SF38pUA44XrhZ9Y0yytqPZxkIXyRYdohPPgGgUASbjEr0jlxjnyoX2Bt-cifp0pJVEMHRo2oFBVFmEM7lHdU3r47ZRxbG4D7hB6PcCt4laA57K4uBqhacKDSvYzizIDDBOX97Cs4hXuwvHpHrkuu_AueDMsEhnEFYfk84lyM4swRExVWjY8ZZFXAfpybeYeGVR6hGIYfUaS52iuSFaiHYpXDlEYcoETYYThQSMRCAFRXrx9A4CytISQtA0dOtJ0i1SY0zZoiTjLeofmWFcmG8Tx5cISiUM8ca0oTYFcuJQcrDEpgkAMuRKQBKm-KjhBt7qsFNSiCEMtEgsmBXKHvS_wZjE4CWysoJMdCVtggRVjxNBl1Rh8AYq3ScD3lV4LN59gKNYixezADnxa9SLNa9Doq8zqDGyh73kWMU6PF1gjNO2RvJDQn8lNAQzTELZyGd2qMZppJBw-AgJjR7-ovM5fo6odnxpsDRqsjnATb6jahQ9tyJZClJNw3WWT2EUy8qox1JV7T0D-p2YuR3Rr6tS34zRWvPEk9wkhuNPnl-lIdOhAROZkjZBql0w2mIa_Sp88uR-FBQl49CcGXNLMNFJPEv4uuPfEnOSM4e9CX5kBncz9Nxx8X-2hExCAe8oOxLhdiO2ZHUKZt2U_vBQUZ-6EiKGMgJR3I09erO1G2a-tiRxNmRTBXlRhZvNOFFRwByE3AxDeUN3J7Rbu-eA1IET8et-Rh8iTDzGE2axjrNJFCnkbwbxKCwqkgaxEIGiQG5eij7UC7UjzlE0wgdMyN5BIvoirjIQpEXK5v4dorsjohTCX1KC_rkswDDKS1ofLPnxHVKC6oEbKIhalaQOSi-S_KHImEuqAcS0sxMk1achd6rV_E8xyjgiOpVHJ1M7bB3ode1sijM1pDg1aE1jwPpTMz2biUx1VW7Fm7cmLGfNuv086N0ID-9vi8F446L_bUjs26-zrX1Iyub5Kcjm-TNpUu2uDfgIy1YrX11eubV6Znv6U9q12rWQYSl5PEATUIqy6Afoxcn5J0EFhUIuuhLDhhsyYxRhypYU8Uxo-cBQ3Q3Bj0uZsw6lEVji8mMhW4XrpBkuhs0xmj9syBE9WrGJquKFeYEoRbiHIegCHRxYaPXHo-UER0puYww5yy1Tni6VAzQWIqUOhPHzAgnDGvK1eLBEM3oNSYXOtkG4x4RIyjZZhHZUjXkBF2Kmh6fWbGQquJPwOpRTDGjb_LWyriGtNSMk4Nvjp1BEBbAJ1gkbZFBkc9CUgoi_ngeasKNcBOi__iKA6iBg7TsJvsGyx5Peuz-i0rO6_6wkFNcPSnk_AL7O6j9HzrtXyXk_Ab2dyDk5MNkDqCIk5BTJJnzk2gAuED19RNTD8zsJq435XKRC604LYnC-5QdRXTNrkNUDoACt9gffDZ8Oxt6svrx6El_Mo6u6HyggF6IB2jcngI2zVCmVCRFxhx-hJoWKGDJyrG6dp5lmpCX2ve0Iznz49glh-xlSug4YWO_jKguJSrtEoImIamIFFM4R9S0sUoVvpB9Re3lqlk1ZCFKVRO67CUmkNVWdcRJSBdzM-n7avQjPmuuJ6StM84lxpWq9KSL4pPITpsIqmMno_dRQ4jSMxe5loAv4NHJaNUuocJRCWFggkJqca-2HUlel0ROQf6lt1b43H1wea4ST_8nnKn-YvpVH8y-egz_Ev7mGv-vy75-L_wJaUKpRCwIuQ2L-mZqmmvY-kZBbcq1A0mGY6I7JcpC1ZnORY3rnl4dzAfkqk2kiey_MLUKij_h_tnvuVV0qpvy7GS6mLgsGndRM45NM5IOviX5UQoUZyDHNzVitNgwEyD6svKlJIKroC8qX4q06MTsXqgIBP6sAiXyo66EyRct3JFEKmFy1HY8kSbLLqyXK6L38CO90Uxqgl-1Tao6RF9TuoTPI_K47JZFRVHJVZatvTKZXLGKkfeoyEtUc4RjduqIiKnskFKIOM8DkD4fpxIXRNTmtdESyNN0ramQVgR5cq8Q4z3y0gTHEo6Rl6R99BTy-s9P_vLnA-h9dr8Xjrdc7C8eFzHyAfbizLP6IfbmcuOUr-x7JiEQ-FnIFPeMCzFCZdhj72jq1cmpj6AHwEyFRdl1GCP6afCQxBLQZWrHU09zocmRFGrBa-xMP2nhZYLelNdWGrymlaqLSzKR5JgqQ40Idkq1wGA8RX_Mm5T5h2Sll4tgCFPFgy4YDb77nIVJb2RprStGZSxD9ZcHwQ2j1CHZmy05DHuEqbOxHCiRk6J7oOobvUobqSJ8BXYog3lOyY5odwlyfJ_A6yWgUGOXp8Ebi3YDQjsX8LI3nahAeVFeXhLTPpQ20tTfXCppRYXNYx1FMyCJvD2gDVT8GgCdNZ5mbR8Foh3BHDLKiaJ4CKUEEAzb956L2hKlF7ahnsh2BwwiIXQYccdQOWxPOxmlurannQ5TNecZKmEulN8JU3MNfgpT7QROHo5RR_OuTs97DJQ6A0V8hshwfLV2e_PnACzjCT2CfdH55EnSYsbrcWxNc39o_xSjRADvE5WsDD1RMu8plHnRm4uIdoodCkSZ6rLQMhgqdeXOapiQG1TAYK3SsiWuMGQlKpVNmEpPm9byY2LzZ9K416tkwexulyBHfx0QUFhI5xiUwxCxU3ESBqEgsFMTHbQTK0pM36FVJJTNJawkVjMC50WloSrQQudgQZFcSSpxF0g20Q4voAosz0cQgFyUp8vPTgJrJ7npBmcpH5KDF6_CZGE7rugmSeWLElkUJLUvVQ8WAkTiFgVTJ1mndJBJOJxmahShv4IVYwz9L0V_XFITCQoMk6UKRaSUM5HTBt302tkUQX7U0lTAFBbRsRutSpcjoi9kyW66m-odYmoNltCj0g1cFW6RTS-q9HWKQnDJ0fTptwY9k9SzfI04LO_uUpFJdBRukqBR7PRJvQQUUjHsLjUrx6Fw7CcO28tP55Nd-8sfSCjdYVB9yFOEPaL3P0KafoN011k8nFA-5CzuTn3sLMo9Z8Em88aqof5chNWDiBxQIl6Wln0kcWK51C4kiu5TFEbKyBLTJF2xGibl_X0x3rPzGKqCZIFefYWH5dBUNAmjoCB1dNpuUV_hGTuLNLEkjb0kTLDdye4CGWngj6Oi03fDaRCvWRpuxAdQtw-MRrGIdsIypGcZvqHQLGlvJA-QmkjShiCE5cpmosgoKDaeoj4epaPGK6XWx5vJ2nSBDqCsrUhZRSakufrybHJV4pC5lsASHH60IgdT1K2UhO4YrYp0dXQVnS_iodHDQFfjiild2gNK0l-F1GBqUD9X2EHEZNDUrAG4Uu3FIZjaprJIoItlrahpPxNy5EhG3Br8gijBlTqacJRWpdzRnPqKHOAZwr4Sympt9fAMfuqAqIwtzcMziFDamtaCajddf-kCH9IlK-r0DG1yIollKKQpblIwUDnN9x2D9J4cOobnZtgu3-IHkJ-uty_ffP3-crv4anf1X-uXtwsUAN5drr4YzvGzw5dXK9z2b5fbl5t3q_Xi3_kDSPvm4tl2HvvPy936aOjzy7-_u1w93v14c7vc_O0v4TGvP9u-vNre3C4ut7eLr778-m9f_eWLxWLxyeKR-_jw0pP_-Ou3X_LiJ4v-MR6Tn12-_ZH___jZ9t70i83L1Zn7IVSz8MUswkd8DJNtlje3j7avN-vFJ4vRc_j7q8vV4mZ9--767KPFT8-2i2lmu7y9Xb58c7ZfAKZZLJ6sd5fLjX2xfn25PevFORnevFzZy-3l7dn8zxfLl99tLl-_ORy7Wd8-fre7udqdObM4ePR6d7m9PXumPyl9fLW93V1tng244cN-lZurq_0i8TW75Xvu2HK73Fy9_ut6uTrTjfzo48X-vz_9aeEW48K7EKcHl7oFb5fXZ7vle7NwhtflL83J49ODzS1Wa_zU9gYrWSwuXy3Oli9uzmSWcd7UjxYXnyz8R4ufDl59c7l7tXixXC032_XierlbvLteLW_XmGfe6fe7y9u1zCdbsrhzUrzwsbz8xDb6_TMHG8lnzxeyhXcv3n3Pfvjs5Zvl7qMQ4qnpFgudSi6pEexf9tnjw1fdubpbvj85jjnvLfLwjs32cKUf8MdqvVn-eOYzzwebS2v57mrx9ur79eK75W6LPxe3l2_Xz7YfBv5o-fVwvn232ZjhBdCNKAyHn1k_HbZXt_yB8nMzfL_c6d9267_v__bq8u1-guX19XA-RNugwg4f_hs) | Interactive 3D circuit view in BenchTwin |
| [`code.ino`](./code.ino)                                                                         | Arduino sketch                   |
| [`diagram.json`](./diagram.json)                                                                 | Wokwi circuit definition         |
| [`libraries.txt`](./libraries.txt)                                                             | Wokwi library list               |
| [`wokwi-project.txt`](./wokwi-project.txt)                                                     | Wokwi starter project link note  |
| [`assets/Servo Control with Potentiometer.png`](./assets/Servo%20Control%20with%20Potentiometer.png) | Wokwi simulation screenshot      |
| [`assets/BenchTwin Project 5 – project report.pdf`](./assets/BenchTwin%20Project%205%20%E2%80%93%20project%20report.pdf) | BenchTwin project report |
| [`assets/benchtwin-project-5.glb`](./assets/benchtwin-project-5.glb) | BenchTwin 3D circuit model |

## Output

- Turning the slider/knob fully left sets the servo to `0°`, centre sets about `90°`, and fully right sets `180°`.
- **Observed Wokwi Output:** LCD line 1 displays `Servo Control`, line 2 displays `Angle: 119°`, and Serial Monitor logs `ADC: 679  Angle: 119`.

## Key Learnings

- ADC resolution (10-bit, `0–1023`) and linear scaling with `map()`.
- How servo PWM works (pulse width encodes target angle).
- Reducing jitter by updating only when the mapped angle changes.
- Powering considerations for motors (current draw and common ground).

## Limitations and Next Improvement

Potentiometer noise can cause small jitter in the angle. A future version can smooth the reading with a moving average, and control the servo from Serial commands or a button instead of a knob.

## Challenge Extensions

- [ ] Add a moving average filter to smooth the input
- [ ] Limit the servo range to 30-150 degrees
- [ ] Control two servos with two potentiometers

## Folder Structure

```text
05-servo-potentiometer/
├── assets/
│   ├── BenchTwin Project 5 – project report.pdf
│   ├── benchtwin-project-5.glb
│   └── Servo Control with Potentiometer.png
├── code.ino
├── diagram.json
├── libraries.txt
├── README.md
└── wokwi-project.txt
```

# TrustShield Database Overview

Database File: `trustshield.db`

## Table: `bip_notifications`

### Schema
| Column | Type | PK |
| :--- | :--- | :--: |
| notification_id | TEXT | Yes |
| user_id | TEXT |  |
| channel | TEXT |  |
| message | TEXT |  |
| sent_at | TEXT |  |

### Sample Data (Max 5 rows)
| notification_id | user_id | channel | message | sent_at |
| --- | --- | --- | --- | --- |
| N-1 | U3 | BiP | Hesabınızda şüpheli işlem tespit edildi. Lütfen doğrulama yapın. | 2026-03-12T08:42:10Z |
| N-2 | U5 | BiP | Güvenlik nedeniyle ek doğrulama (2FA) zorunlu hale getirildi. | 2026-03-12T19:09:20Z |

---

## Table: `case_actions`

### Schema
| Column | Type | PK |
| :--- | :--- | :--: |
| action_id | TEXT | Yes |
| case_id | TEXT |  |
| action_type | TEXT |  |
| actor | TEXT |  |
| note | TEXT |  |
| timestamp | TEXT |  |

### Sample Data (Max 5 rows)
| action_id | case_id | action_type | actor | note | timestamp |
| --- | --- | --- | --- | --- | --- |
| CA-1 | FC-101 | TEMPORARY_BLOCK | SYSTEM | Burst gift card payments detected | 2026-03-12T08:41:00Z |
| CA-2 | FC-101 | BIP_NOTIFY | SYSTEM | User notified to verify activity | 2026-03-12T08:42:00Z |
| CA-3 | FC-102 | OPEN_FRAUD_CASE | SYSTEM | Chargeback received | 2026-03-12T11:01:00Z |
| CA-4 | FC-103 | FORCE_2FA | SYSTEM | High-risk login detected | 2026-03-12T19:09:00Z |

---

## Table: `decisions`

### Schema
| Column | Type | PK |
| :--- | :--- | :--: |
| decision_id | TEXT | Yes |
| user_id | TEXT |  |
| triggered_rules | TEXT |  |
| selected_action | TEXT |  |
| suppressed_actions | TEXT |  |
| timestamp | TEXT |  |

### Sample Data (Max 5 rows)
| decision_id | user_id | triggered_rules | selected_action | suppressed_actions | timestamp |
| --- | --- | --- | --- | --- | --- |
| D-2001 | U3 | RR-02&#124;RR-03 | TEMPORARY_BLOCK | PAYMENT_REVIEW | 2026-03-12T08:41:00Z |
| D-2002 | U4 | RR-04 | OPEN_FRAUD_CASE |  | 2026-03-12T11:01:00Z |
| D-2003 | U5 | RR-01&#124;RR-02 | FORCE_2FA | PAYMENT_REVIEW | 2026-03-12T19:09:00Z |
| D-2004 | U2 | RR-05 | ANOMALY_ALERT |  | 2026-03-12T02:12:00Z |

---

## Table: `events`

### Schema
| Column | Type | PK |
| :--- | :--- | :--: |
| event_id | TEXT | Yes |
| user_id | TEXT |  |
| service | TEXT |  |
| event_type | TEXT |  |
| value | REAL |  |
| unit | TEXT |  |
| meta | TEXT |  |
| timestamp | TEXT |  |

### Sample Data (Max 5 rows)
| event_id | user_id | service | event_type | value | unit | meta | timestamp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EV-1001 | U1 | Paycell | PAYMENT | 780.0 | TRY | merchant=Electronics | 2026-03-12T09:05:00Z |
| EV-1002 | U1 | BiP | LOGIN | 1.0 | COUNT | device=new;ip_risk=medium | 2026-03-12T09:07:00Z |
| EV-1003 | U1 | Paycell | PAYMENT | 820.0 | TRY | merchant=Electronics | 2026-03-12T09:12:00Z |
| EV-2001 | U2 | Superonline | USAGE | 18.4 | GB | night_usage=true | 2026-03-12T02:10:00Z |
| EV-2002 | U2 | Paycell | PAYMENT | 65.0 | TRY | merchant=Grocery | 2026-03-12T12:40:00Z |

---

## Table: `fraud_cases`

### Schema
| Column | Type | PK |
| :--- | :--- | :--: |
| case_id | TEXT | Yes |
| user_id | TEXT |  |
| opened_by | TEXT |  |
| case_type | TEXT |  |
| status | TEXT |  |
| opened_at | TEXT |  |
| priority | TEXT |  |

### Sample Data (Max 5 rows)
| case_id | user_id | opened_by | case_type | status | opened_at | priority |
| --- | --- | --- | --- | --- | --- | --- |
| FC-101 | U3 | SYSTEM | PAYMENT_FRAUD | OPEN | 2026-03-12T08:40:00Z | HIGH |
| FC-102 | U4 | SYSTEM | CHARGEBACK_REVIEW | IN_PROGRESS | 2026-03-12T11:00:00Z | HIGH |
| FC-103 | U5 | SYSTEM | ACCOUNT_TAKEOVER | OPEN | 2026-03-12T19:08:00Z | CRITICAL |

---

## Table: `risk_profiles`

### Schema
| Column | Type | PK |
| :--- | :--- | :--: |
| user_id | TEXT | Yes |
| risk_score | INTEGER |  |
| risk_level | TEXT |  |
| signals | TEXT |  |

### Sample Data (Max 5 rows)
| user_id | risk_score | risk_level | signals |
| --- | --- | --- | --- |
| U1 | 72 | MEDIUM | high_amount_payments&#124;new_device_login |
| U2 | 45 | LOW | night_high_usage |
| U3 | 88 | HIGH | giftcard_burst |
| U4 | 80 | HIGH | chargeback |
| U5 | 90 | HIGH | high_ip_risk_new_device&#124;crypto_payment |

---

## Table: `risk_rules`

### Schema
| Column | Type | PK |
| :--- | :--- | :--: |
| rule_id | TEXT | Yes |
| condition | TEXT |  |
| action | TEXT |  |
| priority | INTEGER |  |
| is_active | INTEGER |  |

### Sample Data (Max 5 rows)
| rule_id | condition | action | priority | is_active |
| --- | --- | --- | --- | --- |
| RR-01 | service == 'BiP' && event_type == 'LOGIN' && meta contains 'device=new' && meta contains 'ip_risk=high' | FORCE_2FA | 1 | True |
| RR-02 | service == 'Paycell' && event_type == 'PAYMENT' && value >= 1000 | PAYMENT_REVIEW | 3 | True |
| RR-03 | service == 'Paycell' && event_type == 'PAYMENT' && meta contains 'merchant=GiftCards' && payments_15min_count >= 2 | TEMPORARY_BLOCK | 2 | True |
| RR-04 | service == 'Paycell' && event_type == 'CHARGEBACK' | OPEN_FRAUD_CASE | 2 | True |
| RR-05 | service == 'Superonline' && event_type == 'USAGE' && value > 15 && meta contains 'night_usage=true' | ANOMALY_ALERT | 4 | True |

---

## Table: `users`

### Schema
| Column | Type | PK |
| :--- | :--- | :--: |
| user_id | TEXT | Yes |
| name | TEXT |  |
| city | TEXT |  |
| segment | TEXT |  |

### Sample Data (Max 5 rows)
| user_id | name | city | segment |
| --- | --- | --- | --- |
| U1 | Ayşe | Istanbul | Individual |
| U2 | Ali | Ankara | Individual |
| U3 | Deniz | Izmir | Individual |
| U4 | Mert | Bursa | SMB |
| U5 | Ece | Antalya | Individual |

---


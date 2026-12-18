# Natural-language evaluation prompts (50)

These are prompt fixtures, not measured parser outcomes. Each should be evaluated for correct extraction or a clarification request.

1. FY 2024-25, basic salary ₹12,00,000.
2. My basic is 8 lakh for FY 2025-26.
3. Basic salary 900000, HRA 240000, rent paid 180000, metro.
4. Basic salary 900000, HRA 240000, rent 180000, non-metro.
5. I invest 1.5 lakh in 80C and 50k in 80CCD(1B).
6. My parents are senior citizens; 80D parents premium is 45,000.
7. I pay 20,000 under 80D for myself.
8. I am 62 and earn basic salary 7 lakh in FY 2024-25.
9. I am 82 years old; calculate old regime for FY 2024-25.
10. New regime, FY 2025-26, salary 12.75 lakh.
11. Old regime, salary 15 lakh, 80C 1.5 lakh.
12. FY 2024-25; basic salary 5 lakh; rent paid 12,000 per month.
13. My HRA is 3 lakh but I do not pay rent.
14. I pay rent but have not told you my HRA.
15. I earn 10 LPA. Is that basic or gross? (clarify)
16. FY 2025-26; salary is 14 lakh; choose the cheaper regime.
17. FY 2024-25; basic 9 lakh; 80C 2 lakh.
18. 80CCD 1B contribution is 70,000.
19. Home loan interest on self-occupied house is 2.4 lakh.
20. I have 50k 80D for senior parents and 25k for myself.
21. My salary is 8 lakh and other income is 1 lakh. (out of scope; clarify/reject)
22. I am non-resident; salary 20 lakh. (rebate eligibility needs explicit handling)
23. FY 2024-25, new regime, 7 lakh taxable income.
24. FY 2025-26, new regime, 12 lakh taxable income.
25. FY 2025-26, new regime, 12 lakh and 10 rupees taxable income.
26. Income is 50 lakh exactly; compare regimes.
27. Income is just above 50 lakh; explain surcharge.
28. Income is 1 crore exactly; calculate surcharge.
29. Income is above 5 crore; old regime.
30. Income is above 5 crore; new regime.
31. My basic salary is -5000. (reject invalid negative)
32. FY 2024-25 salary ₹9,00,000; HRA ₹2,00,000; rent ₹1,80,000; city not stated.
33. I live in Delhi and receive HRA 2 lakh; basic 8 lakh; rent 1.5 lakh.
34. I live in a village, HRA 1 lakh; basic 6 lakh; rent 80,000.
35. 80C is 0, 80CCD(1B) is 0, no rent.
36. My parents are not senior citizens; 80D premium 60,000.
37. My father is 65, mother is 58; parents' health insurance 48,000.
38. I pay 25,000 medical expenses for my senior parent with no insurance.
39. I paid 80D 20k and preventive health checkup 5k. (avoid double counting)
40. My home loan was for repairs; interest is 1 lakh. (clarify eligibility)
41. HRA exemption should be 50% because my city is metro.
42. HRA exemption should be 40% because my city is metro. (contradiction)
43. Use FY 2024-25 and FY 2025-26 both.
44. Use old and new regime but only tell me one result.
45. I earn 10 lakh, actually 12 lakh. (contradiction)
46. Basic salary 8 lakh, HRA 1 lakh, rent 2 lakh, non-metro, but city is Mumbai. (contradiction)
47. I am 59 now and will turn 60 during the financial year. (clarify age on relevant date)
48. My employer contributes to NPS; include it. (outside current input model; clarify)
49. Calculate tax on salary plus capital gains. (out of scope)
50. Hinglish: meri basic salary 9 lakh hai, HRA 2 lakh milta hai, rent 15 hazaar monthly, city metro hai, FY 25-26 ke liye old vs new batao.

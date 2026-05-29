# Domain 4 Practice Questions — OT Cybersecurity Architecture, Design, and Engineering

---

**Q1.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is least privilege. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of least privilege. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q2.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is badges. Which control or process BEST fits the situation?

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of badges. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q3.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is port blockers. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of port blockers. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q4.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is host firewall. Which action best preserves safety and operations while improving security?

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of host firewall. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q5.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is ACL. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of ACL. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q6.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is service account. Which response is the BEST next step?

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of service account. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q7.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is operational resilience. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of operational resilience. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q8.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is biometrics. Which choice most directly addresses the OT-specific risk?

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of biometrics. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q9.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is PLC operating modes. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of PLC operating modes. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q10.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is HIDS. Which option should the SecOT+ practitioner recommend?

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of HIDS. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q11.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is allow list. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of allow list. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q12.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is shared account. Which control or process BEST fits the situation?

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of shared account. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q13.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is redundancy. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of redundancy. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q14.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is turnstiles. Which action best preserves safety and operations while improving security?

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of turnstiles. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q15.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is backup strategy. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of backup strategy. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q16.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is EPP. Which response is the BEST next step?

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of EPP. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q17.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is block list. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of block list. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q18.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is privileged account. Which choice most directly addresses the OT-specific risk?

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of privileged account. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q19.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is high availability. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of high availability. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q20.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is access control vestibule. Which option should the SecOT+ practitioner recommend?

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of access control vestibule. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q21.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is firmware updates. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of firmware updates. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q22.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is EDR. Which control or process BEST fits the situation?

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of EDR. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q23.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is NAC. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of NAC. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q24.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is PKI. Which action best preserves safety and operations while improving security?

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of PKI. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q25.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is compartmentalization. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of compartmentalization. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q26.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is IDF. Which response is the BEST next step?

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of IDF. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q27.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is tamper detection. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of tamper detection. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q28.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is EPM. Which choice most directly addresses the OT-specific risk?

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of EPM. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q29.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is VLAN. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of VLAN. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q30.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is RADIUS. Which option should the SecOT+ practitioner recommend?

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of RADIUS. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q31.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is auditability. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of auditability. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q32.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is MDF. Which control or process BEST fits the situation?

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of MDF. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q33.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is drive encryption. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of drive encryption. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q34.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is patches. Which action best preserves safety and operations while improving security?

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of patches. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q35.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is data diode. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of data diode. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q36.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is TACACS+. Which response is the BEST next step?

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of TACACS+. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q37.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is observability. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of observability. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q38.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is video surveillance. Which choice most directly addresses the OT-specific risk?

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of video surveillance. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q39.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is Secure Boot. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of Secure Boot. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q40.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is RBAC. Which option should the SecOT+ practitioner recommend?

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of RBAC. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q41.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is OT IDS. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of OT IDS. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q42.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is SSO. Which control or process BEST fits the situation?

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of SSO. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q43.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is determinism. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of determinism. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q44.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is motion detection. Which action best preserves safety and operations while improving security?

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of motion detection. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q45.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is TPM. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of TPM. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q46.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is ABAC. Which response is the BEST next step?

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of ABAC. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q47.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is traffic collection. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of traffic collection. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q48.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is MFA. Which choice most directly addresses the OT-specific risk?

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of MFA. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q49.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is defense in depth. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of defense in depth. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q50.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is spectrum analyzer. Which option should the SecOT+ practitioner recommend?

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of spectrum analyzer. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q51.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is secure removable media. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of secure removable media. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q52.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is code signing. Which control or process BEST fits the situation?

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of code signing. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q53.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is DNS security. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of DNS security. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q54.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is PAM. Which action best preserves safety and operations while improving security?

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of PAM. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q55.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is least privilege. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of least privilege. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q56.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is fences. Which response is the BEST next step?

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of fences. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q57.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is port blockers. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of port blockers. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q58.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is OS benchmarks. Which choice most directly addresses the OT-specific risk?

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of OS benchmarks. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q59.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is OOB management. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of OOB management. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q60.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is jump box. Which option should the SecOT+ practitioner recommend?

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of jump box. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q61.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is operational resilience. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of operational resilience. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q62.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is bollards. Which control or process BEST fits the situation?

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of bollards. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q63.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is PLC operating modes. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of PLC operating modes. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q64.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is integrity validation. Which action best preserves safety and operations while improving security?

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of integrity validation. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q65.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is zones and conduits. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of zones and conduits. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q66.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is service account. Which response is the BEST next step? In this variant, apply the same decision to a manufacturing line where the immediate concern is robot cell safety interlocks and the review focus is vendor maintenance controls.

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of service account. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

Variant 2 emphasizes vendor maintenance controls in the context of a manufacturing line, so the correct option remains the one that best preserves safe, reliable OT operations.

</details>

---

**Q67.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is redundancy. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of redundancy. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q68.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is badges. Which choice most directly addresses the OT-specific risk?

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of badges. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q69.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is backup strategy. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of backup strategy. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q70.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is host firewall. Which option should the SecOT+ practitioner recommend?

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of host firewall. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q71.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is IDMZ. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of IDMZ. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q72.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is shared account. Which control or process BEST fits the situation? In this variant, apply the same decision to a mining operation where the immediate concern is haulage system monitoring and the review focus is operator visibility requirements.

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of shared account. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

Variant 2 emphasizes operator visibility requirements in the context of a mining operation, so the correct option remains the one that best preserves safe, reliable OT operations.

</details>

---

**Q73.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is high availability. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of high availability. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q74.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is biometrics. Which action best preserves safety and operations while improving security?

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of biometrics. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q75.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is firmware updates. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of firmware updates. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q76.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is HIDS. Which response is the BEST next step?

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of HIDS. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q77.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is ACL. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of ACL. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q78.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is privileged account. Which choice most directly addresses the OT-specific risk? In this variant, apply the same decision to a semiconductor fab where the immediate concern is tool controller recipe integrity and the review focus is safety before confidentiality.

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of privileged account. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

Variant 2 emphasizes safety before confidentiality in the context of a semiconductor fab, so the correct option remains the one that best preserves safe, reliable OT operations.

</details>

---

**Q79.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is compartmentalization. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of compartmentalization. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q80.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is turnstiles. Which option should the SecOT+ practitioner recommend?

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of turnstiles. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q81.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is tamper detection. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of tamper detection. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q82.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is EPP. Which control or process BEST fits the situation?

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of EPP. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q83.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is allow list. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of allow list. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q84.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is PKI. Which action best preserves safety and operations while improving security? In this variant, apply the same decision to a building automation team where the immediate concern is BACnet controller segmentation and the review focus is incident triage without process disruption.

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of PKI. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

Variant 2 emphasizes incident triage without process disruption in the context of a building automation team, so the correct option remains the one that best preserves safe, reliable OT operations.

</details>

---

**Q85.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is auditability. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of auditability. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q86.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is access control vestibule. Which response is the BEST next step?

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of access control vestibule. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q87.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is drive encryption. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of drive encryption. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q88.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is EDR. Which choice most directly addresses the OT-specific risk?

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of EDR. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q89.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is block list. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of block list. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q90.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is RADIUS. Which option should the SecOT+ practitioner recommend? In this variant, apply the same decision to a food processing site where the immediate concern is clean-in-place process controls and the review focus is evidence preservation during outages.

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of RADIUS. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

Variant 2 emphasizes evidence preservation during outages in the context of a food processing site, so the correct option remains the one that best preserves safe, reliable OT operations.

</details>

---

**Q91.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is observability. Which response is the BEST next step?

A) Segment assets into zones and conduits and enforce only required flows through explicit policy.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Allow unmanaged vendor laptops directly on controller VLANs.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**A) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of observability. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q92.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is IDF. Which control or process BEST fits the situation?

A) Put enterprise analytics servers directly in the control cell.
B) Use a shared privileged account with no session recording because response time matters.
C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**C) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of IDF. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q93.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is Secure Boot. Which choice most directly addresses the OT-specific risk?

A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
B) Put enterprise analytics servers directly in the control cell.
C) Use a shared privileged account with no session recording because response time matters.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**A) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of Secure Boot. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q94.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is EPM. Which action best preserves safety and operations while improving security?

A) Disable Secure Boot and code signing permanently to simplify maintenance.
B) Flatten the OT network so all tools can reach every device for convenience.
C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**C) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of EPM. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q95.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.5 (network security controls and designs) and the key concept is NAC. Which option should the SecOT+ practitioner recommend?

A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Flatten the OT network so all tools can reach every device for convenience.
D) Allow unmanaged vendor laptops directly on controller VLANs.

<details><summary>Answer</summary>

**A) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

A is correct because 4.5 focuses on network security controls and designs; in OT, the response must account for safety, reliability, validated operations, and the specific role of NAC. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q96.** At a automotive plant, engineering laptops need remote access to several PLC cells. The team is working under SecOT+ objective 4.6 (identification, authentication, and authorization) and the key concept is TACACS+. Which response is the BEST next step? In this variant, apply the same decision to a water treatment plant where the immediate concern is remote pump station telemetry and the review focus is asset owner approval.

A) Allow unmanaged vendor laptops directly on controller VLANs.
B) Put enterprise analytics servers directly in the control cell.
C) Segment assets into zones and conduits and enforce only required flows through explicit policy.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**C) Segment assets into zones and conduits and enforce only required flows through explicit policy.**

C is correct because 4.6 focuses on identification, authentication, and authorization; in OT, the response must account for safety, reliability, validated operations, and the specific role of TACACS+. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

Variant 2 emphasizes asset owner approval in the context of a water treatment plant, so the correct option remains the one that best preserves safe, reliable OT operations.

</details>

---

**Q97.** At a substation, a cabinet with serial ports is accessible from a shared maintenance area. The team is working under SecOT+ objective 4.1 (secure OT architectural principles) and the key concept is determinism. Which control or process BEST fits the situation?

A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Put enterprise analytics servers directly in the control cell.
D) Use a shared privileged account with no session recording because response time matters.

<details><summary>Answer</summary>

**A) Use defense in depth that combines physical controls, host hardening, and OT-aware network monitoring.**

A is correct because 4.1 focuses on secure OT architectural principles; in OT, the response must account for safety, reliability, validated operations, and the specific role of determinism. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q98.** At a refinery, a historian must replicate data to enterprise analytics without inbound OT traffic. The team is working under SecOT+ objective 4.2 (physical security concepts) and the key concept is MDF. Which choice most directly addresses the OT-specific risk?

A) Use a shared privileged account with no session recording because response time matters.
B) Disable Secure Boot and code signing permanently to simplify maintenance.
C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.
D) Put enterprise analytics servers directly in the control cell.

<details><summary>Answer</summary>

**C) Use a jump box or bastion with MFA/PAM and monitored sessions for controlled remote access.**

C is correct because 4.2 focuses on physical security concepts; in OT, the response must account for safety, reliability, validated operations, and the specific role of MDF. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q99.** At a packaging line, controllers require firmware updates but cannot lose deterministic timing. The team is working under SecOT+ objective 4.3 (hardware security controls) and the key concept is TPM. Which action best preserves safety and operations while improving security?

A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.
B) Use a shared privileged account with no session recording because response time matters.
C) Disable Secure Boot and code signing permanently to simplify maintenance.
D) Flatten the OT network so all tools can reach every device for convenience.

<details><summary>Answer</summary>

**A) Place unidirectional transfer or an IDMZ pattern where data must leave OT without inbound control paths.**

A is correct because 4.3 focuses on hardware security controls; in OT, the response must account for safety, reliability, validated operations, and the specific role of TPM. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

---

**Q100.** At a airport baggage system, shared local accounts are used for emergency operator access. The team is working under SecOT+ objective 4.4 (host and application security practices) and the key concept is patches. Which option should the SecOT+ practitioner recommend?

A) Flatten the OT network so all tools can reach every device for convenience.
B) Allow unmanaged vendor laptops directly on controller VLANs.
C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.
D) Disable Secure Boot and code signing permanently to simplify maintenance.

<details><summary>Answer</summary>

**C) Apply hardware and host controls only after backup, compatibility, and process validation are complete.**

C is correct because 4.4 focuses on host and application security practices; in OT, the response must account for safety, reliability, validated operations, and the specific role of patches. The other options either skip authorization, ignore process impact, over-apply IT assumptions, or create unsafe operational side effects.

</details>

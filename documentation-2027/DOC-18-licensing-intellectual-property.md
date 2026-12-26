# MARS CITY — Licensing and Intellectual Property
DOC-18 | Revision 1.0 draft | Public

## 1. Purpose
Enable open scientific collaboration while protecting legitimate intellectual property and preserving historical attribution. This proposed framework is not a legal determination or a blanket license.

![Four-part intellectual property framework](assets/diagrams/DOC-18-ip-framework.svg)

*Figure 1 — Proposed intellectual property framework. Original diagram prepared for this document; conceptual, not a legal ownership map.*

## 2. Historical heritage
The program traces its origins to Italian Mars Society research in 2010, with software records dating to 2013. The original development phase was interrupted in 2014 according to the program's historical account; later archived technical records must be preserved. Historical dates, contributor rights and ownership evidence require verification. Detailed evidence belongs in restricted DOC-23.

## 3. Historical software licenses
Preserve original copyright notices, license texts, attribution and redistribution conditions. The historical repository has been described as containing a BSD-style license; verify its exact text, scope and component-specific licenses before reuse. A fork does not transfer copyright or trademark rights. Audit dependencies, assets, documentation and third-party contributions separately.

## 4. Asset classification
Distinguish historical licensed software, approved open scientific outputs, collaborative research outputs, proprietary software and confidential records. Public visibility alone does not grant a reuse license. Private visibility does not establish ownership. Maintain an asset register with author, provenance, rights holder, license, restrictions and review status.

## 5. Proposed licensing options
Evaluate BSD-2-Clause, MIT or Apache-2.0 for eligible new open software; CC BY 4.0 for eligible documentation and illustrations; CC BY or CC0 for suitable approved datasets where rights permit. These are candidates, not licenses granted by this document. Do not relicense third-party material without authority. Review patent provisions and compatibility.

## 6. Proprietary development
Separate Mars Planet Technologies proprietary developments from historical and community assets. Keep analogs.design source, internal architecture and pre-launch roadmap restricted. DOC-13 and DOC-23 remain private. Any reuse of historical code must comply with its applicable license. Document new authorship and contractual rights.

## 7. Collaboration and contributions
Define background and foreground IP, ownership, access, licensing, publication, commercialization and confidentiality before joint work. Evaluate a contributor certificate of origin or contributor agreement with legal review. Neither is adopted automatically. Review contributions for rights, provenance and security.

## 8. Trademarks and historical evidence
Trademark rights are distinct from copyright, patents, software ownership and prior development. Preserve dated evidence and attribution without claiming that historical use automatically establishes present trademark rights. Obtain qualified advice on relevant territories, classes and current use. Do not publish confidential legal strategy.

## 9. Publication and release review
```mermaid
flowchart TD
 A[New asset or contribution] --> B[Identify provenance and rights]
 B --> C{Rights and disclosure approved?}
 C -->|No or uncertain| D[Restrict and resolve]
 C -->|Yes| E{Public release authorized?}
 E -->|No| F[Controlled access]
 E -->|Yes| G[Apply approved license and attribution]
 G --> H[Publish reviewed version]
```
*Figure 2 — Proposed release decision workflow.*

## 10. Data and compliance
Review privacy, research ethics, export controls, confidentiality, patent disclosure and third-party restrictions. Do not publish identifiable or pseudonymized biomedical records. Use approved metadata and controlled access where needed. Assess patentability before public disclosure where relevant.

## 11. Roadmap
IP-01 inventory historical and new assets.
IP-02 audit licenses and dependencies.
IP-03 verify authorship and contractual rights.
IP-04 establish access classifications and release review.
IP-05 evaluate contribution and collaboration agreements.
IP-06 maintain attribution and license registers.
IP-07 prepare restricted historical evidence dossier.
IP-08 obtain qualified legal review of trademark and commercialization issues.
IP-09 periodically review compliance and governance.

## 12. References and status
DOC-02 Heritage; DOC-16 Technology Transfer; DOC-17 Collaborations; DOC-24 Open Science. Restricted DOC-13 and DOC-23 are not published here.
Historical repository: https://github.com/marscity/mars_city
Historical documentation: https://marscity.readthedocs.io/en/latest/
This public draft proposes governance only. No new license, assignment, trademark determination or contributor agreement is enacted by publication.

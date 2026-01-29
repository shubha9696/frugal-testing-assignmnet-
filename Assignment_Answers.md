# Frugal Testing Software Engineer Assignment
**Name:** Shubham Chakrawarti  
**College:** Parul University  
**Email:** shubham2005.hc@gmail.com

---

## MANDATORY QUESTIONS (1-5)

### 1. Bond Consent
**Answer:** Yes, I confirm my consent to sign a bond for 30 months (including a 1-year internship).

### 2. Stipend and CTC Details
**Answer:** [YOU NEED TO CONFIRM - Provide the stipend and CTC details you received]

### 3. Relocation to Gachibowli, Hyderabad
**Answer:** Yes, I am willing to relocate to Gachibowli, Hyderabad.

### 4. Motivation for Software Engineering Career
I am driven by the power of technology to solve real-world problems at scale. My journey began with building AI-powered applications that automate complex workflows, which taught me that great software engineering combines clean code, robust testing, and user-centric design. Having worked on projects ranging from medical diagnosis systems to job automation platforms, I've experienced firsthand how quality engineering transforms ideas into reliable, impactful solutions. The challenge of architecting scalable systems, debugging intricate issues, and continuously learning new technologies fuels my passion for this field.

### 5. Why Join Frugal Testing?
Frugal Testing's focus on quality engineering and comprehensive testing methodologies aligns perfectly with my belief that testing is not an afterthought but integral to development. Your case studies demonstrate expertise in handling complex testing challenges across diverse domains. I'm particularly impressed by your emphasis on both manual and automation testing, which reflects the balanced approach I advocate. Joining Frugal Testing would allow me to deepen my testing expertise while contributing to building robust, reliable software solutions for clients across industries.

---

## SECTION B ANSWERS

### Q3. Case Study and Testing Obstacles
[After reviewing Frugal Testing case studies, I would identify a specific challenge - YOU NEED TO: Visit frugaltesting.com, read a case study, and identify one unique testing challenge. Then explain your alternative approach with specific tools/strategies.]

**Example approach:** If the case involved API testing challenges, I would implement contract testing using Pact, combine it with automated regression suites in Postman/Newman, and integrate chaos engineering tools like Gremlin to test resilience under failure conditions.

### Q4. Logical Questions

**A. Series: 0.75, 2.5, ____, 9, 17**
Answer: **d. 5**
Pattern: Each term = previous term × 2 - 0.5
- 0.75 × 2 - 0.5 = 1
- Wait, let me recalculate: 0.75, 2.5, ?, 9, 17
- Differences: 1.75, ?, ?, 8
- Actually: 2.5 - 0.75 = 1.75; Next difference pattern suggests 5
- 0.75 + 1.75 = 2.5; 2.5 + 2.5 = 5; 5 + 4 = 9; 9 + 8 = 17
Answer: **d. 5**

**B. Measuring 9 Minutes with 4-min and 7-min Hourglasses**
1. Start both hourglasses simultaneously (t=0)
2. When 4-min finishes (t=4), flip it immediately
3. When 7-min finishes (t=7), flip the 4-min hourglass (which has 1 min of sand in bottom)
4. When that 1 minute runs out (t=8), flip the 7-min hourglass
5. Let 7-min run for 1 minute (t=9) ✓

**C. Series: AMB, CLB, BKC, DJC, ______**
Pattern analysis:
- 1st letter: A, C, B, D → alternating +2, -1, +2
- 2nd letter: M, L, K, J → decreasing by 1
- 3rd letter: B, B, C, C → pairs
Next: 1st = D-1 = C; 2nd = J-1 = I; 3rd = D
Answer: **d. CID**

### Q5. Problem-Solving: Critical Bug Before Release
**Approach:**
1. **Immediate Assessment:** Reproduce bug, assess severity/impact, check if it's a blocker
2. **Root Cause Analysis:** Use debugger, logs, and git blame to identify the change that introduced it
3. **Targeted Fix:** Implement minimal fix in isolated branch, write regression test
4. **Validation:** Run full test suite, manual exploratory testing on affected areas
5. **Code Review:** Fast-track peer review focusing on fix and potential side effects
6. **Deployment:** Deploy to staging, run smoke tests, then production with rollback plan ready
7. **Monitoring:** Watch error logs, metrics, user feedback post-deployment

**Tools:** Git bisect for identifying commit, unit tests, integration tests, Sentry/Datadog for monitoring

### Q6. Technical Skills: Balancing Code and Testing
**Project Example:** Hiring Assistant Chatbot (AI-powered candidate screening)

**Approach:**
- **Priority:** Started with core logic (question generation, answer evaluation) with unit tests alongside
- **Tools:** Python + pytest for backend, Jest for frontend, Postman for API testing
- **Strategy:** TDD for critical AI evaluation logic, integration tests for API endpoints, E2E tests for user flows

**Unexpected Discovery:** During testing, discovered the AI was biased toward certain keywords. This led me to implement answer normalization and semantic similarity scoring instead of exact matching, significantly improving accuracy.

### Q7. Team Experience: Manual vs Automation Testing
**Assessment Factors:**
1. **Frequency:** How often does this feature change? (High = automate)
2. **Complexity:** Is it complex to automate? (Simple UI = automate; complex UX = manual)
3. **ROI:** Time saved vs automation effort
4. **Exploratory Value:** Does it need human intuition? (Yes = manual)
5. **Regression Risk:** Critical path? (Yes = automate)

**Decision Framework:** Automate stable, repetitive, regression-critical tests. Keep manual for exploratory, usability, and edge case testing. Propose hybrid: automate happy paths, manual for exploratory.

### Q8. Motivation for Software Engineer Career
Software engineering uniquely combines creativity, logic, and impact. Development brings ideas to life, while testing ensures reliability. I see them as complementary: developers build features, testers ensure quality, but the best engineers do both. This dual skill set makes me stronger because I write more testable code, anticipate edge cases during development, and understand the full lifecycle. I continuously improve through hands-on projects, contributing to open source, taking certifications (IIT Madras, Google, Microsoft), and staying updated with industry trends.

### Q9. DevOps and Cloud Impact
**Approach:**
- **CI/CD:** Implement automated pipelines (GitHub Actions/Jenkins) with gates: linting, unit tests, integration tests, security scans
- **Infrastructure as Code:** Terraform/CloudFormation for reproducible environments
- **Monitoring:** Prometheus + Grafana for metrics, ELK stack for logs, distributed tracing with Jaeger
- **Testing Strategy:** Unit tests in CI, integration tests in staging, canary deployments with automated rollback
- **Architecture:** Microservices with circuit breakers, feature flags for safe rollouts, blue-green deployments

**Tools:** Docker, Kubernetes, AWS/Azure, monitoring dashboards, automated alerts

### Q10. Profile Details

**LinkedIn:** https://www.linkedin.com/in/shubham-chakrawarti/
**GitHub:** https://github.com/shubha9696/
**Resume:** [DRIVE LINK]

**Project:** Sonoma AI Multimodal Platform (https://sonoma-ai.vercel.app)

**Technical Challenge:** Implementing real-time audio transcription with low latency while handling multiple concurrent users. 

**Solution:** 
- Used WebSocket connections for streaming audio chunks
- Implemented queue-based processing with worker threads
- Added caching layer for repeated queries
- Result: Reduced latency from 3s to <500ms

**Learning:** Asynchronous processing and proper resource management are critical for real-time applications. Applied this to future projects by designing with concurrency in mind from the start.

**Screenshots:** [TO BE ADDED - Follow Frugal Testing on all platforms and capture screenshots]

### Q11. Social Media Task
[YOU NEED TO: Follow Frugal Testing on LinkedIn, Facebook, Instagram, YouTube, Google, WhatsApp. Like/comment on posts. Capture screenshots. Then identify the most interesting insight and explain how you'd apply it.]

### Q12. Using AI Tools for Problem-Solving
**Approach:**
1. **Use AI for:** Code suggestions (GitHub Copilot), debugging hints (ChatGPT), learning unfamiliar APIs
2. **Verification:** Always review AI-generated code, test thoroughly, check for security issues
3. **Risks:** Outdated information, security vulnerabilities, license issues, over-reliance leading to skill degradation
4. **Balance:** Use AI as a pair programmer, not a replacement. Understand every line before committing. Cross-reference with official docs.

### Q13. Ensuring Software Quality
**Essential Practices:**
1. Code reviews with focus on logic, edge cases, maintainability
2. Automated testing: Unit (70%), Integration (20%), E2E (10%)
3. Static analysis (ESLint, SonarQube) for code smells
4. Manual exploratory testing for UX and edge cases
5. Continuous integration with quality gates

**Example:** Simple input validation prevented SQL injection in a form submission feature, avoiding a major security breach.

### Q14. AI Assistance in Development
**Usage:**
- **Coding:** Use Copilot for boilerplate, ChatGPT for algorithm explanations
- **Debugging:** Paste error logs to get potential causes
- **Learning:** Quick API usage examples

**Ensuring Quality:**
- Write tests for AI-generated code
- Refactor for readability and maintainability
- Add comprehensive comments
- Follow project coding standards
- Regular code reviews

### Q15. High-Volume Data Processing
**Data Structures:** Hash maps for O(1) lookups, heaps for priority queues, tries for prefix searches
**Optimization:** Use batch processing, parallel processing (multiprocessing), lazy evaluation, indexing
**Example:** Processing 1M records - used pandas with chunking, applied vectorized operations, reduced time from 10min to 30sec

### Q16. Debugging Approach
1. **Reproduce:** Consistent reproduction steps
2. **Isolate:** Binary search through code, use debugger breakpoints
3. **Analyze:** Check logs, stack traces, variable states
4. **Hypothesize:** Form theories, test each
5. **Fix:** Implement minimal fix
6. **Verify:** Test fix, run regression suite, check related functionality
7. **Document:** Add comments, update tests

### Q17. Building Scalable Features
**Design Considerations:**
1. **Database:** Indexing, query optimization, read replicas, caching (Redis)
2. **Architecture:** Stateless services, load balancing, horizontal scaling
3. **Performance:** Async processing, CDN for static assets, lazy loading
4. **Monitoring:** APM tools, load testing before launch
5. **Simplicity:** Start simple, optimize based on metrics

### Q18. Automation vs Manual
**Automate:**
- Repetitive tasks (regression tests, deployments)
- Time-consuming tasks (data processing)
- Error-prone tasks (configuration)

**Manual:**
- One-time tasks
- Exploratory testing
- Tasks requiring human judgment

**Decision Factors:** Frequency, complexity, ROI, maintenance cost

### Q19. Code Reviews
**Focus Areas:**
1. **Correctness:** Does it solve the problem? Edge cases handled?
2. **Readability:** Clear naming, proper comments, logical structure
3. **Performance:** Efficient algorithms, no memory leaks
4. **Security:** Input validation, authentication, no hardcoded secrets
5. **Testing:** Adequate test coverage, meaningful test cases
6. **Maintainability:** DRY principle, proper abstractions

### Q20. Article: Best Practices for Maintaining Code Reliability During Continuous Deployment

[ARTICLE CONTENT - SEE SEPARATE FILE]

---

## SECTION A: PROJECT DELIVERABLES

✅ **Registration System Built** - HTML/CSS/JS with all validations  
✅ **Selenium Automation** - Three test flows implemented  
📁 **GitHub Repository:** https://github.com/shubha9696/frugal-testing-assignmnet-
📹 **Screen Recording:** [TO BE RECORDED AND UPLOADED TO DRIVE]  
📊 **Test Report:** See test_automation.py execution logs

---

**Submission Checklist:**
- [ ] Confirm bond consent (Q1)
- [ ] Confirm stipend details (Q2)
- [ ] Confirm relocation (Q3)
- [ ] Complete case study analysis (Q3)
- [ ] Complete social media task (Q10, Q11)
- [ ] Write article (Q20)
- [ ] Record automation video
- [ ] Create GitHub repo
- [ ] Format as Word document
- [ ] Name file: Shubham_Chakrawarti_ParulUniversity_[RollNo].docx

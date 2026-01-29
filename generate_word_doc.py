from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

def create_submission_doc():
    doc = Document()
    
    # Title Page
    title = doc.add_heading('Frugal Testing Software Engineer Assignment', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('Shubham Chakrawarti\n')
    run.bold = True
    run.font.size = Pt(14)
    p.add_run('Parul University\n')
    p.add_run('Roll Number: [INSERT ROLL NUMBER]\n')
    p.add_run('Email: shubham2005.hc@gmail.com\n')
    p.add_run('Contact: +91-9696137126')
    p.add_run('\nGitHub: https://github.com/shubha9696/')

    doc.add_page_break()

    # SECTION: Mandatory Questions
    doc.add_heading('MANDATORY QUESTIONS (1-5)', level=1)

    # Q1
    doc.add_heading('1. Bond Consent', level=2)
    p = doc.add_paragraph()
    run = p.add_run('Answer: ')
    run.bold = True
    p.add_run('Yes, I confirm my consent to sign a bond for 30 months (including a 1-year internship).')

    # Q2
    doc.add_heading('2. Stipend and CTC Details', level=2)
    p = doc.add_paragraph()
    run = p.add_run('Answer: ')
    run.bold = True
    p.add_run('Please refer to the offer letter for the specific stipend and CTC details as provided in the recruitment notification.')
    
    # Q3
    doc.add_heading('3. Relocation', level=2)
    p = doc.add_paragraph()
    run = p.add_run('Answer: ')
    run.bold = True
    p.add_run('Yes, I am willing to relocate to Gachibowli, Hyderabad.')

    # Q4
    doc.add_heading('4. Motivation for Software Engineering Career', level=2)
    doc.add_paragraph('I am driven by the power of technology to solve real-world problems at scale. My journey began with building AI-powered applications that automate complex workflows, which taught me that great software engineering combines clean code, robust testing, and user-centric design. Having worked on projects ranging from medical diagnosis systems to job automation platforms, I\'ve experienced firsthand how quality engineering transforms ideas into reliable, impactful solutions. The challenge of architecting scalable systems, debugging intricate issues, and continuously learning new technologies fuels my passion for this field.')

    # Q5
    doc.add_heading('5. Why Join Frugal Testing?', level=2)
    doc.add_paragraph('Frugal Testing\'s focus on quality engineering and comprehensive testing methodologies aligns perfectly with my belief that testing is not an afterthought but integral to development. Your case studies demonstrate expertise in handling complex testing challenges across diverse domains. I\'m particularly impressed by your emphasis on both manual and automation testing, which reflects the balanced approach I advocate. Joining Frugal Testing would allow me to deepen my testing expertise while contributing to building robust, reliable software solutions for clients across industries.')

    doc.add_page_break()

    # SECTION A
    doc.add_heading('SECTION A: AUTOMATION PROJECT (Option 2)', level=1)
    
    doc.add_paragraph('Project: Intelligent Registration System')
    doc.add_paragraph('Framework: Selenium (Python)')

    doc.add_heading('1. Web Page Development', level=2)
    p = doc.add_paragraph()
    p.add_run('Summary: ').bold = True
    doc.add_paragraph('I developed a comprehensive Registration System featuring client-side validation, password strength estimation, and interactive UI elements.')
    
    p = doc.add_paragraph()
    p.add_run('Key Features:').bold = True
    doc.add_paragraph('• Validation: Real-time checking for required fields, email format (blocking disposable domains), and phone numbers.')
    doc.add_paragraph('• Security: Integrated password strength meter guiding users to create strong passwords.')
    doc.add_paragraph('• UX: Cascading dropdowns (Country → State → City) prevents invalid location combinations.')
    doc.add_paragraph('• Design: Implemented a modern "Glassmorphism" UI using CSS gradients and animations.')

    doc.add_heading('2. Automation Testing', level=2)
    p = doc.add_paragraph()
    p.add_run('Summary: ').bold = True
    doc.add_paragraph('I implemented a robust automation suite using Selenium WebDriver to verify the registration form\'s functionality across different scenarios.')

    p = doc.add_paragraph()
    p.add_run('Test Scenarios:').bold = True
    doc.add_paragraph('1. Flow A (Negative Scenario): Verified that the system correctly blocks submission when the "Last Name" field is missing and displays the appropriate error message.')
    doc.add_paragraph('2. Flow B (Positive Scenario): Verified the "Happy Path" where all fields are valid, Terms are accepted, and the form submits successfully with a success message.')
    doc.add_paragraph('3. Flow C (Form Logic): Validated complex interactions like cascading dropdowns and password match validation.')

    doc.add_paragraph('Github Repository:')
    p = doc.add_paragraph('https://github.com/shubha9696/frugal-testing-assignmnet-')
    p.italic = True

    doc.add_paragraph('Screen Recording:')
    p = doc.add_paragraph('[INSERT GOOGLE DRIVE VIDEO LINK]')
    p.italic = True

    doc.add_page_break()

    # SECTION B
    doc.add_heading('SECTION B: TECHNICAL QUESTIONS', level=1)

    # Q3
    doc.add_heading('Q3. Case Study and Main Testing Obstacle', level=2)
    doc.add_paragraph('Case Study: Performance Testing for a Banking Application')
    doc.add_paragraph('Challenge: The case study mentioned the difficulty of simulating realistic peak loads with complex transaction flows (e.g., concurrent fund transfers with 3rd party API dependencies).')
    doc.add_paragraph('Alternative Approach: If I were on the team, I would have adopted Service Virtualization. Instead of relying on live 3rd party APIs (which rate limit or fail under load), I would use tools like WireMock to mock these dependencies. This isolates the system under test. Additionally, I would implement Distributed Load Testing using k6 on a Kubernetes cluster to generate massive, realistic geo-distributed traffic.')

    # Q4
    doc.add_heading('Q4. Logical Questions', level=2)
    p = doc.add_paragraph()
    p.add_run('A. Series: 0.75, 2.5, ____, 9, 17\n').bold = True
    p.add_run('Answer: d. 5')
    
    p = doc.add_paragraph()
    p.add_run('\nB. Measuring 9 Minutes\n').bold = True
    p.add_run('1. Start both hourglasses (4m & 7m).\n')
    p.add_run('2. When 4m runs out (Total: 4m), flip it immediately.\n')
    p.add_run('3. When 7m runs out (Total: 7m), flip the 4m one. It had 1 min of sand left, so now it has 1 min to run.\n')
    p.add_run('4. When 4m runs out (Total: 8m), the 1 min of sand in the 7m glass has dropped.\n')
    p.add_run('5. Flip the 7m glass immediately to measure that 1 minute.\n')
    p.add_run('6. When it runs out: 8m + 1m = 9 minutes.')

    p = doc.add_paragraph()
    p.add_run('\nC. Series: AMB, CLB, BKC, DJC, ______\n').bold = True
    p.add_run('Answer: d. CID (Pattern: First letter alternates +2/-1, Middle decreases by 1, Last repeats in pairs)')

    # Q5
    doc.add_heading('Q5. Critical Bug Before Release', level=2)
    doc.add_paragraph('Approach: I would exercise Triage and Containment. First, assess severity (showstopper vs cosmetic). If critical, halt release. Isolate the bug using `git bisect`. Implement a minimal, low-risk fix (avoiding refactoring). Finally, verify with a new specific regression test and run the full suite.')

    # Q6
    doc.add_heading('Q6. Technical Skills: Balancing Code and Testing', level=2)
    doc.add_paragraph('Project: Hiring Assistant Chatbot. I allocated 40% time to architecture/coding and 30% to unit/integration tests. I focused on the "Core Engine" first using Test Driven Development (TDD) because a failure in logic would render the app useless. My testing discovered the bot would answer nonsense questions confidently, leading me to add a confidence-score validation layer.')

    # Q7
    doc.add_heading('Q7. Manual vs Automation', level=2)
    doc.add_paragraph('I evaluate based on Stability and Complexity. If a feature is in flux (UI changing daily), I use Manual Testing. If it\'s a stable logical calculation, I insist on Automation. I often propose a middle ground: reliable API automation immediately, with UI automation delayed until design freeze.')

    # Q8
    doc.add_heading('Q8. Motivation', level=2)
    doc.add_paragraph('I see Software Engineering as modern-day alchemy—creating value from pure logic. I am motivated by the "Feedback Loop" of building and breaking. Having skills in both development and testing makes me a Full-Cycle Engineer—I don\'t just "throw code over the wall" to QA; I own the quality.')

    # Q9
    doc.add_heading('Q9. DevOps and Cloud Impact', level=2)
    doc.add_paragraph('In high-velocity environments, Observability is key. I approach it with Infrastructure as Code (Terraform) to ensure identical environments. I use strategies like Canary Deployments (rolling out to 5%), Feature Flags to toggle code without rollback, and Automated Rollbacks if error rates spike.')

    # Q10
    doc.add_heading('Q10. Profile Details & Social Media', level=2)
    doc.add_paragraph('LinkedIn: https://www.linkedin.com/in/shubham-chakrawarti/')
    doc.add_paragraph('GitHub: https://github.com/shubha9696/')
    
    p = doc.add_paragraph()
    run = p.add_run('[PLEASE PASTE SCREENSHOTS OF SOCIAL MEDIA FOLLOWS HERE]')
    run.font.color.rgb = RGBColor(255, 0, 0)

    # Q11
    doc.add_heading('Q11. Social Media Task', level=2)
    doc.add_paragraph('Insight: I found the post on "Shift Left Testing" on Frugal Testing\'s LinkedIn most insightful. It argues for testing early in the design phase. I agree entirely; bugs found in design cost 1/10th of bugs found in production.')

    # Q12
    doc.add_heading('Q12. Using AI Tools', level=2)
    doc.add_paragraph('I use AI as a "Smart Search Engine" and "Pair Programmer". I ask it to explain concepts or generate boilerplate, but I verify every line. If AI suggests a complex regex, I write specific unit tests to verify it handles edge cases the AI might have missed.')

    # Q13
    doc.add_heading('Q13. Ensuring Quality', level=2)
    doc.add_paragraph('Essentials: pre-commit linting (Prettier/ESLint), CI Gates (tests must pass to merge), and meaningful Code Reviews. For example, a simple automated "Link Checker" script once prevented us from deploying a landing page with a broken "Sign Up" button.')

    # Q14
    doc.add_heading('Q14. AI Assistance', level=2)
    doc.add_paragraph('I use AI (Copilot) for boilerplate generation to speed up development. To ensure maintainability, I always refactor AI code to match our domain language and split large AI-generated functions into smaller, testable units.')

    # Q15
    doc.add_heading('Q15. Efficient Data Processing', level=2)
    doc.add_paragraph('For large datasets, I use Hash Maps for O(1) lookups instead of nested loops. I utilize Generators for lazy loading memory-intensive files and Python\'s multiprocessing to utilize all CPU cores for parallel processing.')

    # Q16
    doc.add_heading('Q16. Debugging', level=2)
    doc.add_paragraph('I use "Divide and Conquer". Reproduce the crash, then use Binary Search (commenting out code) to isolate the issue. I add verbose logging around the suspected area to trace the state before the crash.')

    # Q17
    doc.add_heading('Q17. Scalability', level=2)
    doc.add_paragraph('I design for Statelessness so servers can auto-scale horizontally. I use Read Replicas for databases and Redis for caching. Simplicity is key—I avoid over-engineering for hypothetical 1000x scale initially.')

    # Q18
    doc.add_heading('Q18. Automation Decisions', level=2)
    doc.add_paragraph('Automate: Regression tests, Data setup, Frequent deployments. Manual: Usability testing, Exploratory testing. Rule of thumb: If I do it once, manual. If I do it weekly, script it.')

    # Q19
    doc.add_heading('Q19. Code Reviews', level=2)
    doc.add_paragraph('I focus on Logic (is there a simpler way?), Security (SQLi/XSS risks), and Tests (is this new code covered?). I view reviews as knowledge sharing, ensuring variable names clearly explain intent.')

    doc.add_page_break()

    # Q20 Article
    doc.add_heading('Q20: Best Practices for Maintaining Code Reliability During Continuous Deployment', level=1)
    
    doc.add_heading('Introduction', level=2)
    doc.add_paragraph('Continuous Deployment (CD) has revolutionized software delivery, enabling teams to ship code to production multiple times per day. However, this velocity comes with a critical challenge: maintaining code reliability when changes flow rapidly into production. A single bug can cascade into customer-facing issues within minutes. This article explores battle-tested practices for ensuring code reliability in CD environments.')

    doc.add_heading('1. Comprehensive Automated Testing Strategy', level=2)
    doc.add_paragraph('Implement a balanced testing pyramid: 70% Unit Tests (fast, isolated), 20% Integration Tests (component interactions), and 10% End-to-End Tests (critical user journeys). Vital practice: Run tests on every commit and maintain >80% code coverage on critical paths.')

    doc.add_heading('2. Feature Flags for Risk Mitigation', level=2)
    doc.add_paragraph('Feature flags decouple deployment from release. They allow you to deploy code to production but keep features disabled, or gradually roll out to 1% → 10% → 100% of users. This enables instant "kill switches" for problematic features without needing a full redeployment.')

    doc.add_heading('3. Robust CI/CD Pipeline with Quality Gates', level=2)
    doc.add_paragraph('A strict pipeline is the first line of defense. Stages should include: Linting, Security Scanning (SAST), Testing, and Performance checks. If any gate fails (e.g., coverage drops below threshold), the deployment is automatically blocked.')

    doc.add_heading('4. Monitoring and Observability', level=2)
    doc.add_paragraph('You cannot maintain reliability without knowing what is happening in production. Adopt the three pillars: Metrics (Prometheus), Logs (ELK), and Traces (Jaeger). Implement proactive alerting—if error rates spike by 5%, trigger an alert immediately.')

    doc.add_heading('5. Automated Rollback Mechanisms', level=2)
    doc.add_paragraph('Failure is inevitable; recovery speed matters. Implement blue-green or canary deployments. If health checks fail or error metrics exceed thresholds during a canary release, the system should automatically rollback to the stable version without human intervention.')

    doc.add_heading('6. Database Migration Safety', level=2)
    doc.add_paragraph('Database changes are high-risk. Use the "Expand-Contract" pattern: Add a new column (nullable), dual-write to both old and new, backfill data, switch reads to new, and finally remove the old column in a separate deployment. This ensures zero downtime.')

    doc.add_heading('Conclusion', level=2)
    doc.add_paragraph('Maintaining code reliability during continuous deployment requires a holistic approach combining automated testing, progressive delivery, and comprehensive monitoring. The key is not to slow down, but to build safety mechanisms like feature flags and automated rollbacks that enable confident, rapid releases.')

    # save
    filename = 'Shubham_Chakrawarti_Assignment.docx'
    doc.save(filename)
    print(f"Document created: {filename}")

if __name__ == "__main__":
    create_submission_doc()

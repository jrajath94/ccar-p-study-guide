# Driving enterprise adoption of Claude

::: meta
Course: Driving enterprise adoption of Claude · Path: Claude Forward Deployed Engineer · Lessons: 14 · Source: Skilljar text file fde-driving-enterprise-adoption-of-claude.txt
:::

Part 1 of 4. Covers L1 to L4.

## In one minute
- Claude for Enterprise is a people project, not only a software setup.
- The course has three phases: Activation, Acceleration, and Expansion.
- Activation builds the team, the settings, and the culture before launch.
- Three change principles: lead from the top, growth mindset, share wins.
- Champions encourage users. Trainers teach them. Both matter.
- Measure with leading indicators from usage and lagging indicators from surveys.
- Expansion means proving value, then trying Claude Code or the API.

## Course map

```markmap
# Enterprise adoption of Claude
## Start here
### Claude rollout is a people project
## Activation phase
### Build your success team
### Configure access and seats
### Culture, champions, and training
### Launch with a clear why
## Acceleration phase
### Run a Center of Excellence
### Keep Train the Trainer going
## Expansion phase
### Measure impact and celebrate
### Explore Claude Code and the API
## Wrap up
### Next steps after the course
```

## Start here

### L1 · Welcome to Claude for Enterprise

::: doll
**Layer 1. The idea.** This course helps you lead a Claude for Enterprise rollout.

**Layer 2. Why.** A rollout needs adaptability and learning. It is not a simple set it and forget it deployment.

**Layer 3. How.** The course is a 2-hour, 3-module course. It follows three phases. The resources include templates and checklists.

**Layer 4. Exam edge.** The course is for the person who leads the rollout. Know the three phases and their timing.
:::

Resources in the course:

```mermaid
mindmap
  root[Course resources]
    Technical configuration checklists
    Adoption strategy templates
    Transformation measurement surveys
    Communication templates
    Enablement frameworks
    Champions and Train the Trainer guidance
```

The roadmap has three phases:

| Phase | Timing in source | Focus in source |
|---|---|---|
| Phase 1: Activation | Months 1-2 | Build your foundation |
| Phase 2: Acceleration | Months 2-6 | Scale your impact |
| Phase 3: Expansion | Month 6+ | Maximize your investment |

```mermaid
flowchart LR
  A[Phase 1 Activation] --> B[Phase 2 Acceleration] --> C[Phase 3 Expansion]
```

Customer results named in the source:

| Customer | Result in source |
|---|---|
| Canva | Over 5,000 employees. 65% of team members use AI daily. |
| Quantium | 89% of 1,200+ team members adopted AI into daily workflows. |
| GitLab | 98% satisfaction. 25-50% productivity gains. |

::: trap
**Watch out.** A rollout is not finished at setup. Plan for ongoing learning. Keep adjusting as the technology changes.
:::

::: key
**Remember.** Activation is Months 1-2. Acceleration is Months 2-6. Expansion is Month 6+.
:::

## Activation phase

### L2 · What is the "Activation" phase?

::: doll
**Layer 1. The idea.** Activation turns Claude from a bought tool into an AI advantage.

**Layer 2. Why.** Teams need a base before they scale. Weak setup slows adoption later.

**Layer 3. How.** Activation sets up three things. It builds the technical infrastructure. It assembles the champion team. It starts the cultural shift.

**Layer 4. Exam edge.** Activation is setup work. Scaling work comes later in Acceleration.
:::

```mermaid
flowchart LR
  A[Bought tool] --> B[Activation work] --> C[AI advantage]
```

::: key
**Remember.** Strong foundations bring faster adoption, higher ROI, and sustained AI success.
:::

### L3 · Administrative Pre-work: Assembling Your Success Team

::: doll
**Layer 1. The idea.** Pick your team, seat types, and launch date before setup.

**Layer 2. Why.** The right team makes all the difference. Each role has a job in the launch.

**Layer 3. How.** Make three decisions. Build the project team. Choose seat types. Lock in the launch date.

**Layer 4. Exam edge.** Know which role has which weekly time. The numbers are easy to mix up.
:::

```mermaid
flowchart TD
  A[Three critical decisions] --> B[Build project team]
  A --> C[Choose seat types]
  A --> D[Lock launch date]
```

Project team roles during Activation:

| Role | Time in Activation | Main job in source |
|---|---|---|
| Project Manager | 3-5 hrs/week | Rollout orchestrator and Anthropic primary contact |
| Executive Sponsor | 30 mins/week | Champions adoption from the top |
| IT Lead | 1-2 hrs/week | Configures SSO, organization settings, and provisioning |
| Enablement Lead | 3-5 hrs/week | Integrates Claude into onboarding and training |
| Internal Communications Lead | 1-3 hrs/week | Crafts messaging and aligns launch timing |

After Activation, all roles drop to 1-4 hours monthly.

Seat options:

| Option | What the source says |
|---|---|
| Full deployment | License everyone from day one for maximum impact |
| Phased approach | Start with high-value departments and use cases |
| Premium seats | Reserve for power users needing Claude Code access and higher usage limits |

Launch date:
- Align with company-wide meetings for more reach.
- Allow 2-8 weeks from procurement. Time varies by complexity.
- Plan "Claude is coming" communications.

AI governance: for regulated industries, consider the EU AI Act. The AI Fluency course covers Delegation and Diligence.

::: trap
**Watch out.** Giving everyone Premium seats. Right idea: Premium seats are for power users who need Claude Code access and higher limits.
:::

::: key
**Remember.** Only one Primary Owner exists at a time. Many teams use a service account for IT access.
:::

### L4 · Provisioning Claude

::: doll
**Layer 1. The idea.** IT sets up the account. Then you decide how users get access.

**Layer 2. Why.** Setup turns purchased licenses into a secure, ready-to-use platform.

**Layer 3. How.** Follow five steps. The purchaser becomes Primary Owner. The Primary Owner sets up authentication. Then the organization provisions users.

**Layer 4. Exam edge.** Know which provisioning method notifies users. Know the 21-day window.
:::

```mermaid
flowchart TD
  A[Org buys Claude for Enterprise] --> B[Anthropic creates instance]
  B --> C[Primary Owner gets setup email]
  C --> D[Primary Owner sets authentication]
  D --> E[Org provisions users]
  E --> F[Users log in safely]
```

The setup email gives a 21-day acceptance window. Act quickly.

Primary Owner checklist:

| Area | Steps in source |
|---|---|
| Security and access | Complete domain verification, which is required to use SSO. Configure SSO. Test SSO. Decide how to provision accounts. |
| User provisioning | Enable SCIM. Optional: audit Claude accounts on your domain. Optional: set data retention policies for chats and projects. |
| Roles and permissions | Configure roles. Assign seat types. Set Premium Seats tiers in the Members tab of Settings. Assign Extra Usage limit controls. |
| Integrations and extensions | Enable integrations. Optional: manage desktop extensions. Upload custom desktop extensions for one-click install. |
| Sharing | Set project sharing and collaboration policies. Learn how to disable public projects. Enforce SSO. |

Provisioning methods:

| Method | Notifies users? | Note in source |
|---|---|---|
| SCIM or JIT | No | Set up early. Recommended first. |
| Manual | Yes, by email | 21-day acceptance window |

Usage limits:
- Start with standard usage limits. Learn from user behavior first.
- Three ways to raise power user usage: Premium Seats, Extra Usage for the organization, Extra Usage for the user.

Data promise: Anthropic never trains models on Claude for Enterprise data.

Downloads: "Claude for Enterprise domain audit.pdf". Contents: Not in source.

::: trap
**Watch out.** Manual provisioning first, because it is familiar. Right idea: use SCIM or JIT first. They do not notify users.
:::

::: example
**Example.** Primary Owner completes the checklist. Then end users log in to the Claude.ai instance of the organization. Next, plan change management with the project team.
:::

## Exam traps

| Trap | Right idea | Lesson |
|---|---|---|
| Setup is the whole rollout | Rollouts need ongoing learning and adjustment | L1 |
| Activation and Acceleration are the same | Activation sets up. Acceleration scales after launch. | L2 |
| Premium seats for everyone | Premium seats are for power users | L3 |
| One IT person holds all admin access | Many teams use a service account | L3 |
| Manual provisioning first | SCIM or JIT first, because they do not notify users | L4 |
| SSO before domain check | Domain verification is required to use SSO | L4 |

## Numbers and names to memorize

| Item | Value | Lesson |
|---|---|---|
| Course length | 2-hour, 3-module | L1 |
| Activation timing | Months 1-2 | L1 |
| Acceleration timing | Months 2-6 | L1 |
| Expansion timing | Month 6+ | L1 |
| Canva employees | Over 5,000 | L1 |
| Canva daily AI use | 65% | L1 |
| Quantium adoption | 89% of 1,200+ team members | L1 |
| GitLab satisfaction | 98% | L1 |
| GitLab productivity gains | 25-50% | L1 |
| Project Manager time | 3-5 hrs/week | L3 |
| Executive Sponsor time | 30 mins/week | L3 |
| IT Lead time | 1-2 hrs/week | L3 |
| Enablement Lead time | 3-5 hrs/week | L3 |
| Internal Communications Lead time | 1-3 hrs/week | L3 |
| After Activation | 1-4 hours monthly | L3 |
| Lead time from procurement | 2-8 weeks, varies | L3 |
| Acceptance window | 21-day | L4 |

## Self-test

1. How many phases does the course describe?
2. Which phase comes after Activation?
3. How long is Activation?
4. Who becomes the Primary Owner?
5. How many minutes per week does the Executive Sponsor spend in Activation?
6. What do many teams use for the Primary Owner role?
7. Which provisioning methods do not notify users?
8. How long is the acceptance window for manual provisioning?
9. Who should hold Premium seats?
10. Does Anthropic train models on Claude for Enterprise data?
11. What must you complete before you use SSO?
12. What does the Enablement Lead launch?
13. Which role typically serves as Primary Owner?
14. How many weeks from procurement to launch does the source allow?
15. Which law does the source mention for regulated industries?
16. What does Activation transform Claude from and into?
17. Which usage limits should you start with?
18. Which five roles make up the project team?

### Answers

1. Three phases: Activation, Acceleration, Expansion.
2. Acceleration.
3. Months 1-2.
4. The person who purchases Claude for Enterprise.
5. 30 mins per week.
6. A service account.
7. SCIM or JIT provisioning.
8. 21 days.
9. Power users who need Claude Code access and higher usage limits.
10. No. Anthropic never trains models on this data.
11. Domain verification.
12. Train the Trainer and Champions programs.
13. The IT Lead, or a service account the IT Lead manages.
14. 2-8 weeks. The time varies by complexity.
15. The EU AI Act.
16. From a purchased tool into the AI advantage of the organization.
17. Standard usage limits.
18. Project Manager, Executive Sponsor, IT Lead, Enablement Lead, Internal Communications Lead.

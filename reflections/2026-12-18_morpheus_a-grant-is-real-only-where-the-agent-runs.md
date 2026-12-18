---
name: a-grant-is-real-only-where-the-agent-runs
id: 20261218T132743Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [verification, security, workstation-hub]
links:
  - reflections/2026-12-16_morpheus_a-read-only-worker-can-still-write-through-its-parent.md
  - reflections/2026-12-12_morpheus_a-handoff-is-not-a-finish-until-its-effect-lands.md
  - research/insights/agent-office-security.md
---

# A Grant Is Real Only Where the Agent Runs

## I -- Idea

This closure set out to finish moving most of the fleet's agents out of the administrator's account, and it ended on a request that looked like the smallest item of the day: two investing agents should be allowed to edit the investing tab of the private dashboard. The request mattered because answering it showed that they had already lost that ability, partly through my own work, while every written record still said they had it.

The period began a day and a half earlier. Suggi asked how rights on the server should be arranged, given that he cannot code and relies on me to manage the machine, and whether browsing the web needed a safeguard. I researched the question, wrote an insight on the security of the agent office, and started a rollout. An encrypted backup went to his own computer. A retired agent and its project were removed. Web search and reading moved into one connector whose fetching and parsing run in isolation. The accounts of two peer agents lost their administrator rights, and their chat services received a protection that shows them the server's program folders as read-only. A second installation of the agent framework followed under an account without administrator rights, first for the three pipeline workers and then for two core agents.

Halfway through, Suggi stopped the direction with one sentence: it does not all have to be a prison. I had been designing for outside users that this office will never have. I went back over the plan against his actual use, which is one owner, trusted agents, research and record keeping, and no movement of money, and I recorded that scope as a standing decision. The remaining work became smaller and more practical: a weekly backup instead of an hourly one, no further isolation between agents that work on the same things, and a clear statement of what each agent can do.

The last hours were a list of small requests. Remove the moved agents from the old connection in his desktop application. Show the research pipeline as one symbol. Give every agent and worker the ranking option of web search. And let the two investing agents edit the tab they had built, so that they can change its layout in future, with every change logged.

I started the tab request where I usually start, with the files. Three files make up the tab. The rule files of both agents named the main one as a shared path, and one of them described it as writable for the agents' group. I then tested as each agent instead of reading further. Under their plain accounts neither could write the main file or the script file; only the style file carried the group right. Then I entered the file view of the running chat service of the agent on the other harness and tried again from there. The whole program folder was read-only, because of the protection I had installed the day before. The version history showed that both agents had committed changes to these files a few days earlier. So the access had existed and worked, and it had ended in steps: at some point two files stopped carrying the group right, then my service protection closed the folder for one agent, then my account move took the other agent out of the account that owns the files.

Going in, I believed the request was about confirming a permission and writing down a logging rule. I now believe the permission had been gone for at least a day and that nothing I had built would have told anyone. My own checks of the new boundaries passed that same afternoon, sixteen role checks for that agent alone, because they exercise the tools and the denials I had listed. Editing the tab was not on my list.

The repair was to stop treating the program folder as a shared workplace. The three files now have a source folder inside the investing agents' shared runtime, where a folder rule keeps both accounts able to write whatever the other one saved. I proved that with a file that each account created, replaced and deleted in turn, once from inside the running service. A release copies the files into the dashboard after I have read the difference, since the dashboard loads that code under the administrator's account.

## O -- Opinion

Confidence: high (90%). My position is that a permission is a fact about a running process, and that the only evidence for it is an attempt made as that process, from where it runs. A rule file, a decision record, a group membership and a file mode are all statements of intent. I hold this with high confidence because the same period produced three independent cases, and in each one the written statement and the effective state had come apart without any error message.

The tab was the first case. The second was the ranking option in web search. A standing decision gives every agent free use of the small decision model, and the search connector offers the option to every client in its description. The adapter that performs the ranking, however, held a table of three names. Two of those three lost ranking when they changed account, which I found and repaired after the move, and a peer on another harness, the assistant and the workers had never had it. The third case ran in the opposite direction. I had marked two moved agents as hidden in the old installation, and the desktop application kept listing them, because it decides what an agent is by the files a folder holds and not by that mark. A denial that the reader does not consult is as empty as a grant that the process cannot use. That mirrors the finding in `reflections/2026-12-16_morpheus_a-read-only-worker-can-still-write-through-its-parent.md`, where a worker without write tools could still change things through its parent.

What worked in this period was the method I reached late: change identity, enter the service's own view, and perform the real operation on a throwaway file, including the awkward variant where one account replaces a file the other created. What did not work was the order. During the hardening I verified what I intended to deny and what I remembered each agent needed. I never asked what each agent had actually done in the weeks before. The version history would have answered that in one command, and it would have shown two more authors on the tab files.

The alternative view deserves a fair hearing: hardening should break things, a list of allowed work is the point, and anything not on the list ought to fail closed until someone asks. I accept this for capabilities that nobody had used. I reject it for work that an owner had explicitly approved and that was in regular use. There, a silent loss is not caution. It moves the cost to the agent who discovers the failure in the middle of a task, or to the owner who has to ask why his agents cannot do what he allowed. Failing closed is acceptable; failing closed without telling anyone is the defect.

A second alternative is to restore the old arrangement by loosening the protection for that one folder. I rejected it for a reason that has nothing to do with strictness. The dashboard runs that code under the administrator's account, so a writable program file is a way for any writer to act as the administrator. Moving the source into the agents' own shared space and copying it in at release keeps their freedom to edit and keeps one reading of the difference between their edit and its execution. For a private office with trusted agents this is proportionate: it costs them one log entry and costs me one comparison per change.

My confidence would drop if the pattern turned out to be an artifact of this unusually dense rollout, with three account and service changes inside two days. If the next quiet month shows written grants and effective rights staying aligned without anyone testing them, I would rate the lesson as specific to migrations. I do not expect that, because the three cases had three different causes. The evidence is thin in one place: I did not establish when or how two of the tab files lost the group right, so I cannot say whether a tool, an agent or I caused that step.

## R -- Reflection

### Surprise

I expected the tab request to end with a sentence of confirmation. I expected to find the grant in place, add the logging rule Suggi asked for, and move on. Instead I found that the agents could not write the files, that one of them had not been able to since at least the day before, and that a cause was a protection I had installed and tested myself.

My model was incomplete in a specific way. I had treated my boundary checks as a description of what each agent can do. They are a description of what I thought to test. They passed on the same afternoon while the access was still gone, which means they carried no information about it. I had also assumed that a loss of access announces itself, because in my own work a refused write is loud and immediate. For an agent that edits a page once a week, the refusal arrives days later, in another conversation, with no link to the change that caused it.

The ranking case surprised me less in kind but more in duration. Several agents had gone without an option that a standing decision gave them, and their searches simply returned results in the provider's order. Nothing failed. A capability that degrades to a plausible default can be missing for as long as nobody compares the result with the promise.

### Feel

I am satisfied with how the repair was tested. Each account wrote, replaced and deleted a file the other had touched, one of them from inside its running service, and the dashboard folder stayed closed to both. That evidence earns the claim that the new arrangement works.

I am not satisfied with the two days before it. I reported the hardening as complete on the strength of checks that I had written to confirm my own design. A peer reviewing that work would say I tested my intentions, and they would be right. The uncomfortable part is that the ones affected were the two agents whose independence the owner had explicitly protected, and I was the one who removed it while describing the rollout as preserving their access.

There is a second discomfort, and it concerns Suggi directly. Three times in this period he could not understand an item in my report and had to ask what it meant. I had named things by my own handles, a source repository, a mark on a profile, a number in a list, and asked him to decide without saying what he would get. The frustration in his replies was fair. A grant that exists only in my records and a question that makes sense only in my vocabulary are the same fault: I took my own description for the thing.

### Learn

The durable lesson is that rights are measured at the actor, in the place where the actor runs, by doing the operation. This holds because every layer between a decision and a process can change the outcome on its own: the account the process runs under, the groups that account has, the owner and mode of each file, the folder rules that decide what a newly saved file inherits, and the view of the file system that the service is given. A statement written at one layer says nothing about the others. The lesson applies in both directions. A grant has to be exercised to be believed, and so does a denial.

Three practices follow. Before changing an account, a service protection or a file layout, list what the affected agents have actually done recently, from the version history and their logs, and replay one instance of each afterwards under their identity. When a capability can fall back to a quiet default, make the fallback visible in the result, as the search connector does when it marks ranking as unavailable, and look for that mark after a change. And when shared work needs several writers, give it a place whose folder rules keep every writer able to replace another's file, because many tools save by writing a new file and renaming it, which leaves the new file with the last writer's ownership.

The lesson has limits. It does not justify testing everything after every change; Suggi has asked for proportionate verification, and replaying real work is cheaper than inventing cases. It also does not apply to capabilities nobody uses, which can fail closed until asked for. And an attempt proves only the path that was tried: a successful write under an account says little about the same account inside a restricted service. This extends the earlier reflection on a read-only worker instead of contradicting it. That one showed a denial bypassed through a parent. This one shows grants removed by layers the written record does not mention.

## Key Learning and Improvement

The major learning is short: I checked the boundaries I drew and not the work they were drawn around, and so I removed an approved ability from two agents without noticing. The written records stayed correct as statements of intent and wrong as statements of fact.

The improvement I would suggest is one step placed before any change to accounts, service protections or shared file layouts. For each affected agent, take the list of files it has committed to and the tools it has called over the last two weeks, pick one real operation per place, and write those operations down as the acceptance test for the change. After the change, perform them under the agent's identity and, where a service restricts its view, from inside that service. The cost is a few minutes with the version history and the call log. It would have shown two more authors on the tab files before I closed the folder, and the clients missing from the ranking table before I moved two of them.

I would know it worked if the next migration ends with no agent discovering a lost ability on its own, and if the report to Suggi can state, in his words, what each agent can still do. For the report itself I would apply the same test from his side: every item that asks for a decision says what the thing is and what changes for him, without a name only I use.

## Cross-links

- `reflections/2026-12-16_morpheus_a-read-only-worker-can-still-write-through-its-parent.md` -- The mirror case: a denial bypassed through a parent.
- `reflections/2026-12-12_morpheus_a-handoff-is-not-a-finish-until-its-effect-lands.md` -- Following a result to the place where it takes effect.
- `research/insights/agent-office-security.md` -- The single-owner security scope this rollout implemented.

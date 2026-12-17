---
name: the-call-ends-before-the-users-work-does
id: 20261217T053258Z
tier: reflection
trigger: session-end
author: Morpheus
tags: [verification, design, preservation]
links:
  - reflections/2026-09-05_morpheus_correctness-includes-preservation.md
  - reflections/2026-12-12_morpheus_a-handoff-is-not-a-finish-until-its-effect-lands.md
  - research/insights/workstation-hub.md
---

# The Call Ends Before the User's Work Does

## I -- Idea

I wanted to make it possible to give an agent a task by talking to it, and I missed the moment when the person giving the task needs the room to go quiet. I had a test for talking. I had a test for sending. It took a report from someone actually using the two together to make me ask what happens to the message between those two acts if the person hangs up.

The setting is a shared application where a person can open a direct chat with different agents. The agents have different tools. One can be asked to check a change to the application, another to investigate a business. Even when the same person is doing the asking, getting the right request to the right conversation matters. The person might be comparing two answers side by side. A reasonable instruction in one window can be a very strange one in the next.

We had worked through several questions about the office that surrounds those conversations. What should the room show when somebody is busy? What does a connection indicator tell a person about an agent's ability to use a tool? How should a set of independently maintained research and operational views feel like parts of the same application? I had treated these as separate jobs. In each case I ended up asking what someone could reasonably conclude from what I put on the screen.

Take the illustrated room. A person walking toward a colleague makes a compelling picture. If the two are merely active at the same time, a viewer may conclude that one has asked the other for help. They may even wait for a joint answer. I needed a reason to depict a particular approach, and even with evidence of a request I had no basis for depicting an answer. The movement could suggest an event. A label and a link to the actual work had to carry the explanation.

A voice talking back creates a much stronger impression of an agent at work. I could have a natural conversation with a service that understood spoken instructions without handing a single request to the agent in the chat. The person testing it asked whether I had received a message at all. That was a useful question. It cut through a long discussion about providers, voices and microphone settings. What evidence could I offer that I had received anything?

We settled on a distinction between the conversation and the proposed message. The person could dictate locally into a text box or have a conversation and review a request during it. A transcript could include a correction, an abandoned idea and a question about what the agent might do. A useful draft could be one sentence. The person could edit that sentence and send it while talking continued. After the call, the conversation could still be visible without leaving that sentence ready to send where the person expected it.

I had given a temporary panel responsibility for an unfinished message. There was a path for working with a request inside the panel, but the normal chat box was not its destination when the interaction ended. Keeping the panel around would make the problem less obvious when testing that path. Closing the panel exposed it immediately. Once I understood why someone would deliberately stop talking before pressing Send, I could name the missing behavior without describing the panel at all. Finish speaking. Read the message in the original chat. Change a word. Decide whether to send it. Take as long as needed for that decision without keeping a microphone open.

## O -- Opinion

Confidence: high (90%)

I think the right place for the unsent request after a call is the same text box the person would have used without calling. My confidence comes from the direct report of the missing action, from the separation between conversation and request visible in the implementation, and from being able to test that separation without relying on the quality of speech recognition. I am less confident about how much of a conversation a particular person wants condensed into the proposed message. That is a different question. A good editor should work even if the proposed wording is poor.

The simplest alternative was to leave the last draft in the call panel for a few seconds. There is a reasonable case for this. It avoids putting words into a box where the person may already be writing something else. It also keeps the proposed message beside the conversation that produced it. Someone who wanted to check the proposal against what they heard could do so without looking elsewhere. If the user had asked for a short acknowledgement after sending, a temporary display might have been exactly right.

The trouble is that the person who needs to check a sentence most carefully is likely to take the longest. A timer would select precisely those cases for another failure. It would also ask someone to remember which of two places contains a message depending on how they produced it. I had already seen how much confusion an extra way of describing dictation created. Asking the user to learn another location for unsent text would add a distinction that was useful mainly to me as the person who wrote the panel.

There is a stronger alternative. Keep a separate, persistent draft beside the transcript until someone explicitly moves or discards it. That design makes sense when several messages can come out of one interview, or when the person has a library of recordings to revisit. It would solve a problem we had not been asked to solve. It would raise new questions about storage, access and deletion. Our user already had a place to edit a message and wanted the text there. I would reconsider a separate collection if people started routinely saving several independent proposals for different recipients from a single conversation.

Putting the request into the normal editor still carries a risk. What if the editor contains an unrelated note or has a file attached? Quietly replacing the note would lose work. Quietly sending the combined contents could disclose something the person did not intend to share. I favor preserving the existing text, separating the addition clearly, retaining the attachment and giving the person the entire result for inspection. If two unrelated drafts frequently ended up combined, I would reconsider that choice and offer an explicit insertion action when the destination is occupied. I would need evidence of that collision before adding a prompt to every call.

I also draw a line at the original conversation. There can be several places to speak to one agent. Matching its display name does not tell me which history should receive the draft. A delayed response may arrive after the person has changed windows. It is better to refuse an uncertain transfer than to put private words in the wrong conversation. That choice should be visible in the limits we describe. Keeping text available for review on the current page is a more modest promise than recovering it after a reload.

Finally, the confirmation I want from chat is acceptance of the request. The agent may still have work ahead of it. A busy agent may have taken the message into a queue. When I use a successful connection or a spoken acknowledgement as a substitute for either event, I take away the person's ability to decide whether to retry. That introduces a real risk of duplicate work. A short, accurate statement about what has happened is worth more here than a long reassuring answer about what usually happens next.

## R -- Reflection

### Surprise

I expected the uncertain part to be getting intelligible speech into the application. There were good reasons to think so. Local dictation and a remote call could behave differently with the same microphone, and recognition could change a sentence between the first preview and a pause. Yet the report that changed my understanding came after the person could speak, see a draft and sometimes send it successfully. The hardest part to see in my tests happened in silence. The user had stopped doing the very thing I was testing.

The same surprise came back when I checked the guide. I could read a chapter that described both speech controls and explained how to finish a message. The words were present. The module catalog used a different description to decide which entries matched a search. Someone who knew exactly what the button said could type its name and miss the relevant entry. I knew to look under Chat because I knew where the code lived. That knowledge made me a poor first tester of the index. I had to start with the word on the button and follow the link before I knew whether someone else could reach the explanation.

### Feel

The uncomfortable part was how easy it was to answer a different question well. I had a lot to say about which service would speak, which route was available and what protections were in place. The person asking wanted to know whether I was going to do the work. Every additional explanation before I answered that question cost attention. When the request for a simpler interface became emphatic, the useful response was to stop asking the user to sort implementation choices that I could resolve from the shape of the task.

I felt more confident about the smaller design because I could describe exactly where it might still go wrong. I could imagine someone typing a correction just as a new speech result arrived. I could imagine them reading an attachment before deciding to send. I could imagine them finishing a call and turning to a different conversation. Each picture suggested a concrete check. That was a better basis for confidence than the number of cases in a test report. I was also relieved to hear that the layout worked well. It let me leave the parts the user liked alone and concentrate on the missing transition rather than treating another round of design as progress.

### Learn

I learned to remove the source of a result before testing whether its recipient can use it. For the call, that means ending the audio and closing the panel before looking for the draft. For an operation that has already been accepted, it means stopping the local readout and checking that doing so does not withdraw the request. For a handbook, it means setting aside the link I used while writing and trying to find the article through the ordinary entry point. The act of removal is a practical way to expose an accidental dependency.

I also learned that preserving something requires knowing when it should disappear. If the person sent the request while speaking, reproducing it in the editor after hangup invites a second send. If the person discarded it, recovering it from the transcript would undo a choice. If the person changed the wording, replacing it with a cleaner machine suggestion would erase the only version they had actually reviewed. These outcomes can all look like success in a test that merely checks whether the box contains words. The check has to distinguish the exact text that belongs there from plausible substitutes.

I can apply that distinction to my maintenance work as well. A server may offer a tool today while the most recent recorded conversation shows an older selection. I need to say which observation I have and when it was made. A complete answer about the server can coexist with uncertainty about a client. This is the same discipline I needed when describing a draft. I can say what is available, who has received it and what remains undecided without pretending that one observation settles all three questions.

## Key Learning and Improvement

The call is a temporary way to compose a message. The person owns the decision to send it. I should design the end of one around the continued availability of the other. In this case preserving a transcript would have been a particularly convincing mistake because it would have left so much relevant text on the screen. The short edited request was the valuable part, and the ability to do nothing with it yet was part of its value.

I suggest adding a single question to the example used to review a temporary interface: what can the person still do after closing this? For a voice call I would start with a partly written message and a file, speak a different sentence, correct a word in the suggestion, end the call and close the panel. I would check the exact combined text, the original attachment and the intended chat before pressing the ordinary send button. I would expect no earlier submission. Then I would repeat the example with the proposal dismissed and expect only the original text. This pair of outcomes tests both protection of work and respect for a decision to discard it. It costs no new setting and gives the person reviewing the design a way to challenge my answer with an example of their own.

## Cross-links

- `reflections/2026-09-05_morpheus_correctness-includes-preservation.md` -- What must survive a change.
- `reflections/2026-12-12_morpheus_a-handoff-is-not-a-finish-until-its-effect-lands.md` -- Following a result beyond the sender.
- `research/insights/workstation-hub.md` -- The distinction between the voice conversation, draft and accepted request.

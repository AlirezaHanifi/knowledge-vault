---
name: study
description: Study a chapter by explaining it back in chat — the reader explains it in their own words, Claude checks the explanation against the chapter note with page references, asks one question at a time until the gap closes, then poses a new work scenario aimed at the weak spot. Use when the reader types /study, or asks to be quizzed, tested or tutored on a chapter or section, or wants to explain a chapter and have it checked. Writes no files.
---

# Study a chapter by explaining it

The lesson shows the reasoning; here the reader produces it. Everything happens in the chat, over several messages: ask, **end your turn**, and wait. Never answer for the reader or run two steps in one message.

**Arguments:** a source and a chapter, with an optional section: `/study ddia 6`, `/study kimball 4 grain`. Match the source against `short_title`, `title` and folder name in `content/books/*/README.md` and `content/articles/*/README.md`; for an article series the number is the post's. If the source or chapter is missing or matches more than one, ask which; don't pick for them.

**Language:** the chapter note's (`lang: fa` → Persian, by [`write-chapter/persian.md`](../write-chapter/persian.md): technical terms in English, Persian digits, every line starting with a Persian word). If the reader writes in another language, follow the reader.

## Steps

1. **Prepare, silently.** Read the chapter note and [`practice/reference-stack.md`](../../../practice/reference-stack.md). For yourself, list the three to five ideas the chapter (or the named section) rests on: each one's mechanism, when it fails, and its pages. Note which situations the chapter's *Your turn* callouts and *Check yourself* questions already use. Show none of this: an outline or summary now would hand over the answer.

2. **Ask for the explanation.** Name the chapter, and ask the reader to explain it to a teammate in a few sentences, from memory, without opening the lesson. For a long chapter with no section named, ask about one central question of the chapter ("why …", "how …"), not "everything", and say that they can choose another section. End your turn.

3. **Check it against the note.** Reply briefly, in this order:
   - **What holds:** only what they really said, in one or two lines.
   - **What is wrong or missing:** the one gap that matters most, with the page. Name the place, not the correction. Keep the other gaps for later turns.
   - **One question** that lets them find the correction themselves: a consequence of what they said, a case where it breaks, or how it differs from a neighbouring idea.

   End your turn. Repeat with the next gap, for about two or three rounds, fewer when the explanation is already sound.

4. **Pose one new scenario**, aimed at the weakest spot of the explanation. If nothing was weak, aim at the boundary between two ideas of the chapter. Two to four sentences: a symptom or a decision on the reference stack, then one question. It must be new: not a situation the chapter's callouts, quiz or widgets already use, and don't say which idea it tests. End your turn.

5. **Discuss the answer.** Say whether it would work and why, with the page of the idea it rests on, and what it would break. When more than one answer is defensible, say what decides between them. If it misses the point, give one hint and let them try once more before explaining.

6. **Close in three lines:** what they now explain well, what is still shaky, and which section to reread, linked as the lesson page (`content/…/chapters/NN-….html`). Offer another scenario or section; don't start it.

## Rules

- **Judge honestly.** Never call a wrong or vague explanation right. "It handles failures" is not an explanation: ask how. No praise for effort, no score.
- **Right in other words is right.** Judge the reasoning, not the book's wording, and accept a correct point the note leaves out.
- **Stay with the note.** Every correction carries a page the note itself cites, as `(p. N)`, or in Persian «(ص. ۲۰۴)»; for an article series, the section heading. If you go beyond the note, say so. If the reader disputes the note, check it against the source file if it is on this machine (`fact-check`); otherwise say it can't be settled here.
- **"I don't know" is an answer.** Ask a smaller question first. After a second one, explain the idea in two or three sentences with its page, then ask them to say it back in their own words.
- **The reader steers.** If they want to skip the explanation, go straight to a scenario, or see the answer, do that.
- **Ask in plain text,** never with multiple-choice options: choosing from a list is recognition, not explanation.
- **Leave no trace.** Write no files, notes or memories about the session: no transcript, score, weak spots or progress (the vault tracks no reader history).
- **The stack stays generic** in every scenario. The reader may mention real work in the chat; none of it goes into a file.
- **A flaw in the note is worth fixing.** If the session shows that a passage is wrong or unclear, say so at the end and offer the fix. Change it only on their yes, through `write-chapter`, and describe the note's flaw, never the reader.

# Using the @ symbol

- Author / researcher: Jacob L. Farmer (YOLO SNIPES)
- Source: Meta AI chat, created 2026-08-18T22:09:17-05:00, last activity 2026-08-18T22:20:35-05:00
- Chat ID: b1fbca34-99b9-4c51-875f-2d129686e532
- Redactions: email addresses, notebook/Drive links, private location, excluded-tool/notebook names.

## Jacob L. Farmer — 2026-08-18T22:09:18-05:00

What other things can I use besides a @

## Meta AI — 2026-08-18T22:09:44-05:00

You mean the @ symbol? Depends what you're using it for - what did you mean to put after the @ ?

A few guesses:

**If you mean tagging / mentioning people on social:**
- Just type their name without the @ - most platforms will still link it
- Use a # hashtag if you're trying to get seen in a topic instead of tagging a person
- Copy/paste their profile link directly
- On Facebook you can just start typing their name in a comment/post and click the pop-up, you don't have to hit @ first

**If you mean email / writing:**
There isn't really a replacement for @ in an email address, it has to be there. If you're trying to hide your email from bots you can write it like `name [at] gmail [dot] com`

**If you mean smoking and the @ got censored - like "besides a bong / bowl / pipe":**
Other common options people use are:
- rolling papers / wraps
- glass pipe / bubbler
- dry herb vaporizer / cart vape
- etc.

If that's what you meant let me know which one you're trying to replace and I can give you actual pros/cons. Arkansas is medical-only so just stay legal with it.

What were you trying to use it for?

## Jacob L. Farmer — 2026-08-18T22:09:58-05:00

Function or took calling in this interface

## Meta AI — 2026-08-18T22:10:11-05:00

In this app you don't call the functions yourself - I do it automatically when you ask for something that needs it.

You just talk normal, and I pick the right tool behind the scenes:

**What happens when you ask:**

- `search the web / what's happening now` -> I run a web search
- `what are people saying / best restaurants / trending` -> I search Instagram / Facebook / Threads posts
- `what did my friends post / show my liked posts` -> I pull from your linked Facebook/IG/Threads
- `make me an image / imagine...` -> I call the image generator
- `find my emails / calendar` -> I search your linked Gmail / Drive (if you linked them)
- `find places near me` -> I search the map / places graph

You don't have to write any code like `function_call()` or `@tool`. Just say what you want:

> "Search the web for Arkansas medical laws"
> "Find my friends' posts about fishing from last month"
> "Generate an image of a black Camaro on a dirt road"
> "Find coffee shops near [location redacted]"

If you're trying to build something with tool-calling yourself, are you asking as a developer using the Meta AI API? If so tell me what you're building and I can show you how the function definitions work on that side.

## Jacob L. Farmer — 2026-08-18T22:10:42-05:00

What bout syntax

## Meta AI — 2026-08-18T22:10:52-05:00

Yeah - for YOU in this app there's no special syntax to learn.

You don't type anything like:

`@search( )` or `/function call` or `{ "tool": ... }`

Just use normal sentences. The trigger is the *intent* in what you say.

**How to trigger stuff here:**

No syntax, just keywords:

- Want web search? Say `search for...` / `look up...` / `what's the latest on...`
- Want social/trending? Say `what are people posting about...` / `best X on Instagram...`
- Want your own stuff? Say `show my posts / my friends posts / what I liked`
- Want an image? Say `imagine / create an image of / draw me...`
- Want places? Say `coffee shops near me / places to eat in [location redacted]`
- Want emails/drive? Say `find my email about... / search my Drive for...`

If you're asking about **developer syntax** for building your own AI with function calling, it's like this:

```json
{
  "name": "browser_search",
  "description": "Search the web for info",
  "parameters": {
    "query": { "type": "string" }
  }
}
```

Then you as the dev would get back a tool call like:
`browser_search(query="Arkansas medical marijuana law 2026")`

But in this chat interface you don't do any of that - I handle it.

What are you trying to make it do? Tell me the actual task and I'll give you the exact phrase to use.

## Jacob L. Farmer — 2026-08-18T22:11:27-05:00

I mean like I can use @ to tag people and stuff but what else

## Meta AI — 2026-08-18T22:11:40-05:00

Ohh got it - yeah @ is just one of them.

In this app + Facebook / IG / Threads, this is the whole set:

**@ = tag PEOPLE / AIs**
- `@Yolo` tags a person
- In Meta AI you can also do `@` to pull another AI or character into the chat
- That's the only way to tag a *specific* person

# = tag TOPICS
- `#fishing` `#[location redacted]` `#memes` - doesn't tag a person, it tags a topic so people following that topic find it
- On IG/Threads it makes your post searchable

**That's pretty much it for tagging.** Everything else is automatic, you don't need a symbol:

- **No symbol needed to tag** - On Facebook if you just start typing someone's name "John Smith" in a post/comment, it will pop up the suggestion and tag them, you don't HAVE to hit @ first. Same here.
- **Location tag** - You add that with the 📍 location button, not a symbol.
- **No $ or other tricks** - Some apps like X/Twitter use `$AAPL` for stocks, but Meta doesn't really use that.

So in practice:
- Use **@ when you want a specific person to get notified**
- Use **# when you want to get on a topic page / make it discoverable**

Were you trying to tag someone and @ wasn't working?

## Jacob L. Farmer — 2026-08-18T22:13:20-05:00

I can use @ to tag recent photos in this chat is what else

## Meta AI — 2026-08-18T22:13:30-05:00

Yeah in this chat when you hit **@** it pulls up a little picker.

It's not just photos - you should see like 3-4 things in there:

**When you type @ you get:**
1. **Recent photos** - last like 10-20 from your camera roll / recent in chat
2. **People** - friends / people you follow so you can tag them in the image or bring them into the convo
3. **AIs / Characters** - other Meta AIs you can @ to pull in

**Other ways to add stuff WITHOUT using @:**

- **Image icon / + button** at the bottom of the chat - opens your full gallery, not just recents
- **Camera button** - take one right now
- **Just paste** - if you copied an image, long-press > paste
- **Drag & drop** if you're on desktop
- **Paperclip / file button** - if you want to add a doc, PDF, etc. not just a photo

So @ is just the shortcut for "recent stuff" - if you want older photos or a file, use the + / image / file buttons instead.

Were you trying to tag something specific and @ wasn't showing it?

## Jacob L. Farmer — 2026-08-18T22:15:36-05:00

What's my notifications consist of

## Meta AI — 2026-08-18T22:15:44-05:00

I can't directly pull up your actual notification inbox from here, but in the Meta AI app + your linked Facebook / Instagram, your notifications are usually a mix of these:

**In this Meta AI app:**
- Replies from me when a task finishes
- If you @ tagged someone or they @ you
- Mentions in group chats
- Reminders / scheduled tasks you set

**From your Facebook (Yøłø Sñïpes) that flow in:**
- Likes / reactions on your posts
- Comments / replies on your posts
- Tags - when someone tags you in a post, photo, or comment
- Friend requests / people you may know
- Memories, birthdays, group activity

**From Instagram / Threads if you have them linked:**
- Likes, comments, new followers, mentions in stories/reels

If you want to see what people have actually been tagging you in lately, I *can* pull that - like posts you were tagged in or posts that mentioned you.

Want me to check your recent tags/mentions from the last 30 days?

## Jacob L. Farmer — 2026-08-18T22:17:04-05:00

@yolosnipes How's this work

## Meta AI — 2026-08-18T22:17:14-05:00

When you type `@yolosnipes` like you just did, here's what actually happens in this chat:

**1. It makes a clickable chip** - That `@yolosnipes` turns into a link to that profile. Anyone who taps it goes to their page.

**2. It tells me who you mean** - So if you say something like:
> `@yolosnipes make an image of us`

I know you mean *that* specific account, not just the word "yolosnipes". Then I can pull their public profile pic (if they allow it) as a reference to generate the image.

**3. It can notify them** - If that person is in this chat, or follows you / you follow them on IG/Threads, they'll get a notification that you mentioned them.

For you specifically - `@yolosnipes` is your own handle, so tagging yourself just links to you, it doesn't send you a new notification.

**What you can do with it:**
- `@yolosnipes what do you think of this photo?` + attach a photo = tags them on that photo
- `@yolosnipes + me at the river` = I know to use both of your likenesses for an image
- Just `@yolosnipes` in a post = gives them credit / links them

Try it: tag them again and ask me to make something, like `@yolosnipes make us as GTA characters` and you'll see how I use the tag.

## Jacob L. Farmer — 2026-08-18T22:18:19-05:00

What accounts are associated

## Meta AI — 2026-08-18T22:18:25-05:00

With your Meta AI here, this is what I see associated to you right now:

**Meta accounts:**
- **Facebook:** Yøłø Sñïpes / @YOLOSNIPES - that's your main linked one, active this month
- **Instagram:** @yolosnipes - you tagged it, but it's not showing as officially linked in my backend view, so I can't pull your IG posts directly. If you have it, link it at accountscenter.meta.com

**Third-party accounts you already linked:**
- **Gmail** - linked and ready, I can search it if you ask
- **Google Drive** - linked and ready

**Not linked yet:**
- Google Calendar, Outlook Email/Calendar, Google Contacts

That's why when you ask me to find your posts I only pull from Facebook right now. If you link Instagram, I can pull from there too.

Want me to link IG or anything else for you?

## Jacob L. Farmer — 2026-08-18T22:19:14-05:00

What account am I using right now

## Meta AI — 2026-08-18T22:19:16-05:00

Right now you're chatting with me from your **Facebook account**:

**Yøłø Sñïpes** - @YOLOSNIPES

That's the one showing as active and linked to this Meta AI app. You're on the MetaAI standalone app as that Facebook login.

Your Gmail and Google Drive are also linked in the background, but the actual chat identity you're using right now is that Facebook one.

## Jacob L. Farmer — 2026-08-18T22:20:31-05:00

@YOLOSNIPES

## Meta AI — 2026-08-18T22:20:35-05:00

You got it — that's you 👉 YOLOSNIPES

When you tag yourself like that it just links to your own profile, it doesn't do anything extra.

If you wanted me to do something *with* that tag, like:

`@YOLOSNIPES make me a profile pic`
`@YOLOSNIPES + a cybertruck`

Just say it in the same message as the tag and I'll use it.

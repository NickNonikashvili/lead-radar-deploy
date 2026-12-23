-- AFTERSKY GameInfo (ModuleScript, ReplicatedStorage.Shared.GameInfo): the version, patch notes and credits shown on the title.
-- Every update: raise Version, add ONE block at the top of News, in plain player language. No spoilers and no secrets.
local I = {}
I.Version = "1.0"
I.News = {
	{ Version = "1.0", Title = "The Waking", Lines = {
		"A new title screen, settings and pause menu.",
		"Every beast and object now has its real-life size.",
		"57 stars with upgraded abilities that grow at mastery 150 and 300.",
		"Smoother movement, fairer hits and dozens of fixes.",
	} },
}
-- Fill in real names before release. Keep the licence lines for anything you add from outside.
I.Credits = {
	{ "Created by", { "YOUR STUDIO NAME" } },
	{ "Thank you", { "Everyone who tested the early world", "Every player who remembers a star" } },
}
return I

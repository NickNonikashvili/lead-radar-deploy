-- extra mock pieces SpliceFx needs (appended after mock_world.lua, so its locals are in scope)
defEnum("KeyCode", { ButtonA = 1000, Space = 32 })
defEnum("UserInputState", { Begin = 0, Change = 1, End = 2, Cancel = 3 })
defEnum("ContextActionResult", { Pass = 0, Sink = 1 })
defClass("TextButton", "TextLabel", { props = { AutoButtonColor = P("bool", true) }, events = { "Activated" } })
Mock.casBound = {}
defClass("ContextActionService", "Instance", {
	methods = {
		BindAction = function(self, name, fn, touch, ...)
			Mock.casBound[name] = fn
		end,
		UnbindAction = function(self, name)
			Mock.casBound[name] = nil
		end,
	},
})
local baseNewWorld = Mock.newWorld
function Mock.newWorld()
	local dm = baseNewWorld()
	local cas = newInst("ContextActionService")
	cas._p.Name = "ContextActionService"
	setParentRaw(cas, dm)
	table.clear(Mock.casBound)
	return dm
end

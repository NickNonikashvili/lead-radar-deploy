-- AFTERSKY ScaleAudit (ModuleScript, ServerScriptService.Tools.ScaleAudit)
-- Brings every beast and map item to its real-life size, using ReplicatedStorage.Shared.RealScale (1 metre = 3 studs).
-- It measures each model's own box, so it also repairs models that were imported with the wrong unit.
-- Safe to run twice: a model that is already right is left alone.
--
-- Run it in Studio's command bar in Edit mode (save a version of the place first):
--   local A = require(game.ServerScriptService.Tools.ScaleAudit)
--   A.Report(workspace)              -- prints what is wrong, changes nothing
--   A.Fix(game.ServerStorage.Monsters)   -- templates first: spawned copies then come out right by themselves
--   A.Fix(workspace)                 -- then what is already placed on the map
--
-- Kits (shanties, residential towers): put one finished building in ONE Model and set its attribute
-- RealScaleKit = "Shanty_" or "Sky_Resi_". The whole building is scaled once. Loose kit pieces are only reported.
local RS = game:GetService("ReplicatedStorage")
local ScaleData = require(RS:WaitForChild("Shared"):WaitForChild("RealScale"))

local A = {}
A.Tolerance = 0.03            -- 3 percent off counts as right
A.ShapeTolerance = 0.15       -- the three sides must agree this well, otherwise the model was changed: report only
A.Kits = { Shanty_ = 0.80, Sky_Resi_ = 0.80 }
local IGNORE = { HumanoidRootPart = true, Hitbox = true, Hurtbox = true, Blocker = true, RootPart = true }

local function visibleParts(inst)
	local list = {}
	if inst:IsA("BasePart") then
		table.insert(list, inst)
	end
	for _, p in ipairs(inst:GetDescendants()) do
		if p:IsA("BasePart") and not IGNORE[p.Name] and p.Transparency < 1 then
			table.insert(list, p)
		end
	end
	return list
end

-- the model's box in its own axes (the axes of its biggest mesh), plus the lowest point and centre in the world
local function measure(inst)
	local parts = visibleParts(inst)
	if #parts == 0 then
		return nil
	end
	local biggest, vol = parts[1], 0
	for _, p in ipairs(parts) do
		local v = p.Size.X * p.Size.Y * p.Size.Z
		if v > vol then
			biggest, vol = p, v
		end
	end
	local frame = biggest.CFrame
	local lo, hi = Vector3.new(1, 1, 1) * math.huge, Vector3.new(1, 1, 1) * -math.huge
	local wlo, whi = lo, hi
	for _, p in ipairs(parts) do
		local h = p.Size / 2
		for x = -1, 1, 2 do
			for y = -1, 1, 2 do
				for z = -1, 1, 2 do
					local w = (p.CFrame * CFrame.new(h.X * x, h.Y * y, h.Z * z)).Position
					local l = frame:PointToObjectSpace(w)
					lo, hi = lo:Min(l), hi:Max(l)
					wlo, whi = wlo:Min(w), whi:Max(w)
				end
			end
		end
	end
	return hi - lo, wlo, whi
end
A.Measure = measure

local function sorted(v)
	local t = { v.X, v.Y, v.Z }
	table.sort(t)
	return t
end

-- how much to multiply the model by, and whether its shape still matches the shipped model
local function ratio(size, target)
	local a, b = sorted(size), sorted(target)
	local r = b[3] / math.max(a[3], 0.001)
	local r2 = b[2] / math.max(a[2], 0.001)
	return r, math.abs(r2 / r - 1) <= A.ShapeTolerance
end

local function kitOf(name)
	for prefix, f in pairs(A.Kits) do
		if name:sub(1, #prefix) == prefix then
			return prefix, f
		end
	end
	return nil
end

local function insideKitModel(inst)
	local p = inst.Parent
	while p and p ~= game do
		if p:GetAttribute("RealScaleKit") then
			return true
		end
		p = p.Parent
	end
	return false
end

-- scale and keep the feet where they were
local function apply(inst, r)
	local _, lo, hi = measure(inst)
	if inst:IsA("Model") then
		inst:ScaleTo(inst:GetScale() * r)
		local _, lo2, hi2 = measure(inst)
		local dx = (lo.X + hi.X) / 2 - (lo2.X + hi2.X) / 2
		local dz = (lo.Z + hi.Z) / 2 - (lo2.Z + hi2.Z) / 2
		inst:PivotTo(inst:GetPivot() + Vector3.new(dx, lo.Y - lo2.Y, dz))
	else
		inst.Size = inst.Size * r
		local _, lo2 = measure(inst)
		inst.CFrame = inst.CFrame + Vector3.new(0, lo.Y - lo2.Y, 0)
	end
	inst:SetAttribute("RealScaled", true)
end

local function each(root, fn)
	local function visit(inst)
		if inst:IsA("Model") and inst:GetAttribute("RealScaleKit") then
			fn(inst, "kit")
			return
		end
		if (inst:IsA("Model") or inst:IsA("MeshPart")) and not ScaleData.Ambiguous[inst.Name] then
			local d = ScaleData.Get(inst.Name)
			if d and d.Kind ~= "weapon" and d.Kind ~= "pickup" then
				fn(inst, "model", d)
				return                    -- do not look for models inside a model
			end
		end
		for _, c in ipairs(inst:GetChildren()) do
			visit(c)
		end
	end
	visit(root)
end

local function run(root, fix)
	local n = { right = 0, wrong = 0, fixed = 0, loose = 0, changed = 0 }
	each(root, function(inst, what, d)
		if what == "kit" then
			local f = A.Kits[inst:GetAttribute("RealScaleKit")]
			if not f then
				warn("[ScaleAudit] unknown RealScaleKit on " .. inst:GetFullName())
			elseif math.abs(inst:GetScale() / f - 1) > A.Tolerance then
				n.wrong = n.wrong + 1
				print(("[ScaleAudit] building %s: scale %.2f should be %.2f"):format(inst:GetFullName(), inst:GetScale(), f))
				if fix then
					apply(inst, f / inst:GetScale())
					n.fixed = n.fixed + 1
				end
			else
				n.right = n.right + 1
			end
			return
		end
		if kitOf(inst.Name) then
			if not insideKitModel(inst) then
				n.loose = n.loose + 1
			end
			return
		end
		local size = measure(inst)
		if not size then
			return
		end
		local r, same = ratio(size, d.Target)
		if math.abs(r - 1) <= A.Tolerance then
			n.right = n.right + 1
		elseif not same then
			n.changed = n.changed + 1
			warn(("[ScaleAudit] %s has a different shape from the shipped model (%.1f x %.1f x %.1f). Check it by hand"):format(
				inst:GetFullName(), size.X, size.Y, size.Z))
		else
			n.wrong = n.wrong + 1
			print(("[ScaleAudit] %s x%.3f  (%.1f x %.1f x %.1f, should be %.1f x %.1f x %.1f)"):format(inst:GetFullName(), r,
				size.X, size.Y, size.Z, d.Target.X, d.Target.Y, d.Target.Z))
			if fix then
				apply(inst, r)
				n.fixed = n.fixed + 1
			end
		end
	end)
	print(("[ScaleAudit] %s: %d right, %d wrong, %d fixed, %d changed shapes, %d loose kit pieces"):format(root.Name,
		n.right, n.wrong, n.fixed, n.changed, n.loose))
	return n
end

function A.Report(root)
	return run(root, false)
end

function A.Fix(root)
	return run(root, true)
end

-- Combat numbers follow the body: reach and telegraphs shrink with the beast, but never below what a player can read.
function A.Reach(name, designedReach)
	local d = ScaleData.Get(name)
	return math.max(designedReach * (d and d.Factor or 1), 4)
end

-- An invisible hit box for small beasts, so they stay fair to hit. Never smaller than RealScale.MinHitbox on any side.
function A.AddHitbox(model)
	local size = measure(model)
	local root = model.PrimaryPart or model:FindFirstChildWhichIsA("BasePart", true)
	if not size or not root or model:FindFirstChild("Hitbox") then
		return nil
	end
	local m = ScaleData.MinHitbox
	local box = Instance.new("Part")
	box.Name = "Hitbox"
	box.Transparency = 1
	box.CanCollide = false
	box.CanTouch = false
	box.CanQuery = true
	box.Massless = true
	box.Size = Vector3.new(math.max(size.X, m), math.max(size.Y, m), math.max(size.Z, m))
	local _, lo, hi = measure(model)
	box.CFrame = root.CFrame.Rotation + Vector3.new((lo.X + hi.X) / 2, lo.Y + box.Size.Y / 2, (lo.Z + hi.Z) / 2)
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = root
	weld.Part1 = box
	weld.Parent = box
	box.Parent = model
	return box
end

return A

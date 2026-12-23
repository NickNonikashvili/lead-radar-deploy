-- ScaleAudit: wrong sizes, wrong import units, turned and lying models, kits, changed shapes, running twice
local S = MockServices
local checks, bad = 0, 0
local function check(n, ok, e) checks = checks + 1 if not ok then bad = bad + 1 print("  FAIL  " .. n .. "  -> " .. tostring(e)) end end
local shared = MockNewInstance("Folder") shared.__props.Name = "Shared" shared.Parent = S.ReplicatedStorage
local R = require(MockScript("ModuleScript", "RealScale", shared, "Shared/RealScale.lua"))
local A = require(MockScript("ModuleScript", "ScaleAudit", S.ServerScriptService, "Server/ScaleAudit.lua"))
local realPrint, quiet = print, true
print = function(...) if not quiet then realPrint(...) end end
local function box(name, sx, sy, sz, cf, parts)
	local m = MockNewInstance("Model") m.__props.Name = name m.Parent = S.Workspace
	-- two halves along X, plus an oversized invisible hitbox that must be ignored
	for i = 1, 2 do
		local p = MockNewInstance("MeshPart") p.__props.Name = "Mesh" .. i p.__props.Transparency = 0
		p.__props.Size = Vector3.new(sx / 2, sy, sz) p.__props.CFrame = cf * CFrame.new((i - 1.5) * sx / 2, 0, 0) p.Parent = m
	end
	local h = MockNewInstance("Part") h.__props.Name = "Hitbox" h.__props.Transparency = 1 h.__props.Size = Vector3.new(90, 90, 90) h.__props.CFrame = cf h.Parent = m
	m.__props.__pivot = cf
	return m
end
local function near(a, b) return math.abs(a - b) < 0.02 * math.max(1, math.abs(b)) end
local n, kinds = 0, {}
for name, d in pairs(R.Models) do
	kinds[d.Kind or d.kind or "?"] = true n = n + 1
	local g = R.Get(name)
	if not R.Ambiguous[name] and g.Kind ~= "weapon" and g.Kind ~= "pickup" and not name:find("^Shanty_") and not name:find("^Sky_Resi_") and n % 9 == 0 then
		for _, wrong in ipairs({ 1 / (g.Factor or 1), 0.0328, 100, 1 }) do
			local cf = CFrame.new(40, 200, -70) * CFrame.Angles(0, 0.7, 0)
			local m = box(name, g.Target.X * wrong, g.Target.Y * wrong, g.Target.Z * wrong, cf)
			local _, lo, hi = A.Measure(m)
			A.Fix(m)
			local size, lo2, hi2 = A.Measure(m)
			check(name .. " x" .. wrong, near(size.X, g.Target.X) and near(size.Y, g.Target.Y) and near(size.Z, g.Target.Z), size.X .. "/" .. g.Target.X)
			check(name .. " keeps its feet", math.abs(lo.Y - lo2.Y) < 0.01 and math.abs((lo.X + hi.X) - (lo2.X + hi2.X)) < 0.02, lo.Y - lo2.Y)
			local again = A.Fix(m)
			check(name .. " second run changes nothing", again.fixed == 0 and again.right == 1, again.fixed)
			m:Destroy()
		end
	end
end
local function first(kind) for name, d in pairs(R.Models) do if R.Get(name).Kind == kind and not R.Ambiguous[name] then return name, R.Get(name) end end end
local name, d = "Rust_Rat", R.Get("Rust_Rat")
local m = box(name, d.Target.X * 3, d.Target.Y, d.Target.Z, CFrame.new(0, 5, 0))
local r = A.Fix(m) check("a changed shape is reported, not scaled", r.changed == 1 and r.fixed == 0, r.changed) m:Destroy()
m = box(name, d.Target.X * 2, d.Target.Y * 2, d.Target.Z * 2, CFrame.new(0, 5, 0))
r = A.Report(S.Workspace) check("report changes nothing", r.wrong == 1 and r.fixed == 0 and near((A.Measure(m)).X, d.Target.X * 2)) 
A.Fix(S.Workspace) local hb = m:FindFirstChild("Hitbox") hb:Destroy()
local h = A.AddHitbox(m) check("small beast gets a fair hit box", h and h.Size.X >= R.MinHitbox and h.Size.Y >= R.MinHitbox and h.Size.Z >= R.MinHitbox, h and h.Size.Y) m:Destroy()
-- a building kit: scaled once as a whole
local b = MockNewInstance("Model") b.__props.Name = "House" b:SetAttribute("RealScaleKit", "Shanty_") b.Parent = S.Workspace b.__props.__pivot = CFrame.new(0, 0, 0)
for i = 0, 1 do local p = MockNewInstance("MeshPart") p.__props.Name = "Shanty_Wall" p.__props.Transparency = 0 p.__props.Size = Vector3.new(10, 10, 1) p.__props.CFrame = CFrame.new(i * 10, 5, 0) p.Parent = b end
A.Fix(S.Workspace) local bs = A.Measure(b) check("house scaled as one", near(bs.X, 16) and near(bs.Y, 8), bs.X)
r = A.Fix(S.Workspace) check("house scaled only once", near((A.Measure(b)).X, 16) and r.fixed == 0, r.fixed) b:Destroy()
print = realPrint
print(checks .. " scale checks on a sample of " .. n .. " models, " .. bad .. " failed, " .. #ERRORS .. " script errors")
for i = 1, math.min(#ERRORS, 5) do print("  ERROR " .. ERRORS[i]:sub(1, 400)) end

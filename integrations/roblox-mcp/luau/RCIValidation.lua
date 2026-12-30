-- RCIValidation.lua
-- In-Studio validation helpers for RCI character rigs, scene containers, and safety checks.
-- Place in ReplicatedStorage.RCI_Modules.RCIValidation

local RCIValidation = {}

function RCIValidation.validateCharacterRig(model: Model): { ok: boolean, issues: { string }, rigType: string? }
	local issues = {}
	local humanoid = model:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		table.insert(issues, "Missing Humanoid inside " .. model:GetFullName())
		return { ok = false, issues = issues, rigType = nil }
	end

	local hrp = model:FindFirstChild("HumanoidRootPart")
	if not hrp then
		table.insert(issues, "Missing HumanoidRootPart inside " .. model:GetFullName())
	end

	local head = model:FindFirstChild("Head")
	if not head then
		table.insert(issues, "Missing Head inside " .. model:GetFullName())
	end

	local rigType = humanoid.RigType.Name
	if rigType ~= "R15" and rigType ~= "R6" then
		table.insert(issues, "Unexpected RigType: " .. tostring(rigType))
	end

	return {
		ok = #issues == 0,
		issues = issues,
		rigType = rigType,
	}
end

function RCIValidation.validateSceneContainer(sceneFolder: Instance): { ok: boolean, issues: { string } }
	local issues = {}
	for _, required in ipairs({ "Environment", "Cast", "Props", "VFX" }) do
		if not sceneFolder:FindFirstChild(required) then
			table.insert(issues, string.format("Scene '%s' missing subfolder '%s'", sceneFolder.Name, required))
		end
	end
	return {
		ok = #issues == 0,
		issues = issues,
	}
end

return RCIValidation

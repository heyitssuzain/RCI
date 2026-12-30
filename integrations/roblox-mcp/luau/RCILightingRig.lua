-- RCILightingRig.lua
-- Signature cinematic lighting presets for Roblox Studio (protects white hair detail & dark hair silhouettes).
-- Place in ReplicatedStorage.RCI_Modules.RCILightingRig

local Lighting = game:GetService("Lighting")

local RCILightingRig = {}

RCILightingRig.Presets = {
	cathedral_wedding_warm = {
		ClockTime = 16.8,
		Brightness = 2.4,
		Ambient = Color3.fromRGB(78, 62, 58),
		OutdoorAmbient = Color3.fromRGB(115, 92, 80),
		ColorShift_Top = Color3.fromRGB(255, 224, 185),
		AtmosphereDensity = 0.28,
		AtmosphereColor = Color3.fromRGB(235, 205, 175),
		BloomIntensity = 0.28,
		BloomThreshold = 1.1,
		Contrast = 0.08,
		Saturation = 0.05,
		TintColor = Color3.fromRGB(255, 244, 232),
	},
	moonlit_gothic = {
		ClockTime = 23.5,
		Brightness = 1.5,
		Ambient = Color3.fromRGB(48, 56, 78),
		OutdoorAmbient = Color3.fromRGB(74, 88, 122),
		ColorShift_Top = Color3.fromRGB(180, 205, 255),
		AtmosphereDensity = 0.36,
		AtmosphereColor = Color3.fromRGB(110, 128, 168),
		BloomIntensity = 0.24,
		BloomThreshold = 1.15,
		Contrast = 0.12,
		Saturation = -0.15,
		TintColor = Color3.fromRGB(220, 230, 255),
	},
	monochrome_studio = {
		ClockTime = 14.0,
		Brightness = 2.2,
		Ambient = Color3.fromRGB(120, 120, 124),
		OutdoorAmbient = Color3.fromRGB(145, 145, 150),
		ColorShift_Top = Color3.fromRGB(245, 245, 250),
		AtmosphereDensity = 0.12,
		AtmosphereColor = Color3.fromRGB(220, 220, 226),
		BloomIntensity = 0.15,
		BloomThreshold = 1.25,
		Contrast = 0.06,
		Saturation = -0.05,
		TintColor = Color3.fromRGB(255, 255, 255),
	},
	rainy_night_street = {
		ClockTime = 21.5,
		Brightness = 1.2,
		Ambient = Color3.fromRGB(38, 48, 66),
		OutdoorAmbient = Color3.fromRGB(58, 72, 96),
		ColorShift_Top = Color3.fromRGB(140, 175, 220),
		AtmosphereDensity = 0.42,
		AtmosphereColor = Color3.fromRGB(85, 102, 130),
		BloomIntensity = 0.30,
		BloomThreshold = 1.05,
		Contrast = 0.14,
		Saturation = -0.10,
		TintColor = Color3.fromRGB(215, 228, 250),
	},
	golden_hour_nostalgia = {
		ClockTime = 17.6,
		Brightness = 2.6,
		Ambient = Color3.fromRGB(92, 68, 56),
		OutdoorAmbient = Color3.fromRGB(135, 98, 76),
		ColorShift_Top = Color3.fromRGB(255, 200, 145),
		AtmosphereDensity = 0.24,
		AtmosphereColor = Color3.fromRGB(245, 195, 150),
		BloomIntensity = 0.30,
		BloomThreshold = 1.1,
		Contrast = 0.07,
		Saturation = 0.08,
		TintColor = Color3.fromRGB(255, 238, 218),
	},
}

local function getOrCreate(className: string, name: string): Instance
	local existing = Lighting:FindFirstChild(name)
	if existing and existing.ClassName == className then
		return existing
	end
	local inst = Instance.new(className)
	inst.Name = name
	inst.Parent = Lighting
	return inst
end

function RCILightingRig.applyPreset(presetName: string)
	local preset = RCILightingRig.Presets[presetName]
	assert(preset, "Unknown RCI lighting preset: " .. tostring(presetName))

	Lighting.ClockTime = preset.ClockTime
	Lighting.Brightness = preset.Brightness
	Lighting.Ambient = preset.Ambient
	Lighting.OutdoorAmbient = preset.OutdoorAmbient
	Lighting.ColorShift_Top = preset.ColorShift_Top

	local atmosphere = getOrCreate("Atmosphere", "RCI_Atmosphere") :: Atmosphere
	atmosphere.Density = preset.AtmosphereDensity
	atmosphere.Color = preset.AtmosphereColor

	local bloom = getOrCreate("BloomEffect", "RCI_Bloom") :: BloomEffect
	bloom.Intensity = preset.BloomIntensity
	bloom.Threshold = preset.BloomThreshold

	local cc = getOrCreate("ColorCorrectionEffect", "RCI_ColorCorrection") :: ColorCorrectionEffect
	cc.Contrast = preset.Contrast
	cc.Saturation = preset.Saturation
	cc.TintColor = preset.TintColor

	local dof = getOrCreate("DepthOfFieldEffect", "RCI_DepthOfField") :: DepthOfFieldEffect
	dof.FarIntensity = 0.22
	dof.NearIntensity = 0.05
	dof.InFocusRadius = 12
end

function RCILightingRig.setFocusDistance(distanceStuds: number)
	local dof = Lighting:FindFirstChild("RCI_DepthOfField")
	if dof and dof:IsA("DepthOfFieldEffect") then
		dof.FocusDistance = math.max(distanceStuds, 1)
	end
end

return RCILightingRig

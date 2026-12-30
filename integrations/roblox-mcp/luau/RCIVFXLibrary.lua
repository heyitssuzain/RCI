-- RCIVFXLibrary.lua
-- Lightweight, performance-safe Roblox-native VFX presets for cinematic scenes.
-- Place in ReplicatedStorage.RCI_Modules.RCIVFXLibrary

local RCIVFXLibrary = {}

local function newEmitter(parent: Instance, name: string, props: { [string]: any }): ParticleEmitter
	local emitter = Instance.new("ParticleEmitter")
	emitter.Name = name
	for key, value in pairs(props) do
		(emitter :: any)[key] = value
	end
	emitter.Parent = parent
	return emitter
end

function RCIVFXLibrary.addDustMotes(parent: Instance): ParticleEmitter
	return newEmitter(parent, "RCI_DustMotes", {
		Rate = 12,
		Lifetime = NumberRange.new(4, 7),
		Speed = NumberRange.new(0.2, 0.7),
		SpreadAngle = Vector2.new(180, 180),
		Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.08),
			NumberSequenceKeypoint.new(0.5, 0.14),
			NumberSequenceKeypoint.new(1, 0.04),
		}),
		Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 1),
			NumberSequenceKeypoint.new(0.2, 0.45),
			NumberSequenceKeypoint.new(0.8, 0.55),
			NumberSequenceKeypoint.new(1, 1),
		}),
		Color = ColorSequence.new(Color3.fromRGB(255, 240, 210)),
		LightEmission = 0.6,
	})
end

function RCIVFXLibrary.addRain(parent: Instance): ParticleEmitter
	return newEmitter(parent, "RCI_Rain", {
		Rate = 40,
		Lifetime = NumberRange.new(0.6, 0.9),
		Speed = NumberRange.new(45, 58),
		EmissionDirection = Enum.NormalId.Bottom,
		Size = NumberSequence.new(0.06),
		Transparency = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.7),
			NumberSequenceKeypoint.new(0.5, 0.45),
			NumberSequenceKeypoint.new(1, 0.85),
		}),
		Color = ColorSequence.new(Color3.fromRGB(200, 220, 255)),
		Orientation = Enum.ParticleOrientation.VelocityParallel,
	})
end

function RCIVFXLibrary.addImpactSparks(parent: Instance, color: Color3?): ParticleEmitter
	return newEmitter(parent, "RCI_ImpactSparks", {
		Rate = 0,
		Lifetime = NumberRange.new(0.25, 0.55),
		Speed = NumberRange.new(12, 24),
		SpreadAngle = Vector2.new(180, 180),
		Drag = 4,
		Size = NumberSequence.new({
			NumberSequenceKeypoint.new(0, 0.18),
			NumberSequenceKeypoint.new(1, 0),
		}),
		Color = ColorSequence.new(color or Color3.fromRGB(255, 230, 180)),
		LightEmission = 1,
	})
end

function RCIVFXLibrary.emitBurst(emitter: ParticleEmitter, count: number)
	emitter:Emit(math.clamp(math.floor(count), 1, 120))
end

return RCIVFXLibrary

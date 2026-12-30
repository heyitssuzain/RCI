-- RCICameraDirector.lua
-- Reusable dual-format (9:16 & 16:9) cinematic camera controller for Roblox Studio.
-- Place in ReplicatedStorage.RCI_Modules.RCICameraDirector

local TweenService = game:GetService("TweenService")
local RunService = game:GetService("RunService")

local RCICameraDirector = {}

export type CameraPose = {
	position: Vector3,
	target: Vector3,
	fov: number,
}

export type ShotSpec = {
	shotId: string,
	sceneId: string,
	shotType: string,
	movement: string,
	duration: number,
	easingStyle: Enum.EasingStyle?,
	easingDirection: Enum.EasingDirection?,
	startPose: CameraPose,
	endPose: CameraPose?,
	vertical9x16: { startPose: CameraPose?, endPose: CameraPose? }?,
	horizontal16x9: { startPose: CameraPose?, endPose: CameraPose? }?,
}

local function toCFrame(pose: CameraPose): CFrame
	return CFrame.lookAt(pose.position, pose.target)
end

local function resolvePoses(shot: ShotSpec, formatName: string?): (CameraPose, CameraPose)
	local startPose = shot.startPose
	local endPose = shot.endPose or shot.startPose

	if formatName == "9:16" and shot.vertical9x16 then
		startPose = shot.vertical9x16.startPose or startPose
		endPose = shot.vertical9x16.endPose or shot.vertical9x16.startPose or endPose
	elseif formatName == "16:9" and shot.horizontal16x9 then
		startPose = shot.horizontal16x9.startPose or startPose
		endPose = shot.horizontal16x9.endPose or shot.horizontal16x9.startPose or endPose
	end

	return startPose, endPose
end

function RCICameraDirector.applyPose(camera: Camera, pose: CameraPose)
	camera.CameraType = Enum.CameraType.Scriptable
	camera.CFrame = toCFrame(pose)
	camera.FieldOfView = pose.fov
end

function RCICameraDirector.playShot(camera: Camera, shot: ShotSpec, formatName: string?): RBXScriptConnection?
	local startPose, endPose = resolvePoses(shot, formatName)
	RCICameraDirector.applyPose(camera, startPose)

	local duration = math.max(shot.duration or 0, 0)
	if duration <= 0 then
		return nil
	end

	local style = shot.easingStyle or Enum.EasingStyle.Sine
	local direction = shot.easingDirection or Enum.EasingDirection.InOut
	local startCF = toCFrame(startPose)
	local endCF = toCFrame(endPose)

	local elapsed = 0
	local connection: RBXScriptConnection
	connection = RunService.RenderStepped:Connect(function(dt)
		elapsed += dt
		local rawAlpha = math.clamp(elapsed / duration, 0, 1)
		local alpha = TweenService:GetValue(rawAlpha, style, direction)

		camera.CFrame = startCF:Lerp(endCF, alpha)
		camera.FieldOfView = startPose.fov + (endPose.fov - startPose.fov) * alpha

		if rawAlpha >= 1 then
			connection:Disconnect()
		end
	end)

	return connection
end

function RCICameraDirector.playSequence(camera: Camera, shots: { ShotSpec }, formatName: string?, onShotStart: ((ShotSpec) -> ())?)
	for _, shot in ipairs(shots) do
		if onShotStart then
			onShotStart(shot)
		end
		local conn = RCICameraDirector.playShot(camera, shot, formatName)
		task.wait(math.max(shot.duration or 0, 0))
		if conn and conn.Connected then
			conn:Disconnect()
		end
	end
end

return RCICameraDirector

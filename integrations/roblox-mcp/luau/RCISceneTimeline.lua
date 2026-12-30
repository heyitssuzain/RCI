-- RCISceneTimeline.lua
-- Shared deterministic timeline clock coordinating animations, cameras, VFX, and audio markers.
-- Place in ReplicatedStorage.RCI_Modules.RCISceneTimeline

local RCISceneTimeline = {}
RCISceneTimeline.__index = RCISceneTimeline

export type TimelineEvent = {
	time: number,
	kind: string, -- "animation" | "camera" | "vfx" | "audio" | "callback"
	label: string,
	handler: () -> (),
}

function RCISceneTimeline.new(sceneId: string)
	local self = setmetatable({}, RCISceneTimeline)
	self.sceneId = sceneId
	self.events = {} :: { TimelineEvent }
	self.isPlaying = false
	self._cancelToken = 0
	return self
end

function RCISceneTimeline:addEvent(timeSeconds: number, kind: string, label: string, handler: () -> ())
	table.insert(self.events, {
		time = math.max(timeSeconds, 0),
		kind = kind,
		label = label,
		handler = handler,
	})
end

function RCISceneTimeline:sortEvents()
	table.sort(self.events, function(a, b)
		return a.time < b.time
	end)
end

function RCISceneTimeline:play(tailPadSeconds: number?)
	self:sortEvents()
	self._cancelToken += 1
	local token = self._cancelToken
	self.isPlaying = true

	local startClock = os.clock()
	for _, ev in ipairs(self.events) do
		while self.isPlaying and self._cancelToken == token do
			local elapsed = os.clock() - startClock
			local remaining = ev.time - elapsed
			if remaining <= 0 then
				break
			end
			task.wait(math.min(remaining, 0.05))
		end

		if not self.isPlaying or self._cancelToken ~= token then
			break
		end

		local ok, err = pcall(ev.handler)
		if not ok then
			warn(string.format("[RCI:%s] Event '%s' (%s) failed: %s", self.sceneId, ev.label, ev.kind, tostring(err)))
		end
	end

	if tailPadSeconds and tailPadSeconds > 0 and self.isPlaying and self._cancelToken == token then
		task.wait(tailPadSeconds)
	end

	if self._cancelToken == token then
		self.isPlaying = false
	end
end

function RCISceneTimeline:stop()
	self._cancelToken += 1
	self.isPlaying = false
end

return RCISceneTimeline

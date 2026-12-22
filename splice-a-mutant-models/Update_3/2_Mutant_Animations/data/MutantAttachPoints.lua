--[[
	Grow a Mutant - Update 3 attachment points per body (blender/u3/manim_index.py). Data only.
	bone = the rig part it rides on (Rig_<bone>; Root = the model's root part);
	offset = from that bone's joint, kit frame (X = left, Y = up, Z = forward), studs at scale 1;
	rest = the same point from the model origin in the rest pose.
]]
return {
	Blob = {
		Mouth = {
			bone = "Body",
			offset = { 0, 1.288, 1.188 },
			rest = { 0, 1.288, 1.388 },
		},
		HeadTop = {
			bone = "Body",
			offset = { 0, 2.85, 0 },
			rest = { 0, 2.85, 0.2 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.011, 1.506, 1.124 },
			rest = { -0.011, 1.506, 1.324 },
		},
		HitCentre = {
			bone = "Body",
			offset = { -0.026, 1.443, 0.061 },
			rest = { -0.026, 1.443, 0.261 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.912, -0.748, 1.341 },
			rest = { 1.955, 0.423, 2.152 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.882, -0.973, 1.288 },
			rest = { -2.001, 0.355, 2.097 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.261 },
			rest = { 0, 0, 0.261 },
		},
	},
	Ant = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.015, 1.011 },
			rest = { 0, 1.775, 1.571 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.74, 0.46 },
			rest = { 0, 2.5, 1.02 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.003, 0.339, 0.436 },
			rest = { 0.003, 1.939, 0.436 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, -0.133, 0.105 },
			rest = { 0, 1.467, 0.105 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.004, -0.249, -0.181 },
			rest = { 0.006, 0.624, -1.89 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.365, -2.005, 0.742 },
			rest = { 1.105, 0.015, 1.602 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.365, -2.005, 0.742 },
			rest = { -1.105, 0.015, 1.602 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.028 },
			rest = { 0, 0, 0.028 },
		},
	},
	Beetle = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.13, 0.77 },
			rest = { 0, 1.13, 1.27 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.88, 0.2 },
			rest = { 0, 1.88, 0.7 },
		},
		Chest = {
			bone = "Body",
			offset = { 0, 0.586, -0.13 },
			rest = { 0, 1.486, -0.13 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.683, 0.335 },
			rest = { 0, 1.583, 0.335 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.461, -0.936, 0.797 },
			rest = { 1.461, 0.044, 1.617 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.457, -0.936, 0.799 },
			rest = { -1.457, 0.044, 1.619 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.076 },
			rest = { 0, 0, -0.076 },
		},
	},
	Gecko = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.135, 1.051 },
			rest = { 0, 1.175, 1.771 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.86, 0.5 },
			rest = { 0, 1.9, 1.22 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.034, 0.321, 0.401 },
			rest = { 0.034, 1.041, 0.301 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.784, -0.241 },
			rest = { 0, 1.504, -0.341 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0, 2.284, -1.122 },
			rest = { 0, 2.884, -2.002 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.312, -0.831, 0.656 },
			rest = { 1.332, 0.029, 1.116 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.31, -0.831, 0.657 },
			rest = { -1.33, 0.029, 1.117 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.09 },
			rest = { 0, 0, -0.09 },
		},
	},
	Rat = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.075, 0.737 },
			rest = { 0, 2.025, 1.237 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.65, 0.3 },
			rest = { 0, 2.6, 0.8 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.007, 0.773, 0.406 },
			rest = { -0.007, 1.523, 0.206 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.602, 0.685, -0.005 },
			rest = { 0.602, 1.435, -0.205 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.931, -0.578, -0.643 },
			rest = { 1.931, 0.082, -1.543 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.223, -1.016, 0.8 },
			rest = { 0.643, 0.804, 1.22 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.223, -1.016, 0.8 },
			rest = { -0.643, 0.804, 1.22 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.415 },
			rest = { 0, 0, 0.415 },
		},
	},
	Slug = {
		Mouth = {
			bone = "StalkR",
			offset = { 0.3, -0.492, 0.408 },
			rest = { 0, 1.408, 1.508 },
		},
		HeadTop = {
			bone = "StalkR",
			offset = { 0.3, 0.07, -0.02 },
			rest = { 0, 1.97, 1.08 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, 1.195, 0.926 },
			rest = { 0.001, 1.195, 0.426 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 1.433, 0.051 },
			rest = { 0, 1.433, -0.449 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.449 },
			rest = { 0, 0, -0.449 },
		},
	},
	Mole = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.213, 0.683 },
			rest = { 0, 2.263, 0.882 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.9, 0.16 },
			rest = { 0, 2.95, 0.36 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.013, 0.613, 0.313 },
			rest = { 0.013, 1.513, 0.263 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.046, 0.601, 0.567 },
			rest = { 0.046, 1.501, 0.517 },
		},
		TailTip = {
			bone = "Tail",
			offset = { -0.157, -0.117, -0.533 },
			rest = { -0.111, 0.439, -1.082 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.189, -1.529, 0.149 },
			rest = { 0.809, 0.421, 0.449 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { 0.5, -0.68, 1.769 },
			rest = { -0.12, 1.27, 2.069 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.562 },
			rest = { 0, 0, 0.562 },
		},
	},
	Scorpion = {
		Mouth = {
			bone = "Body",
			offset = { 0, -0.067, 1.023 },
			rest = { 0, 0.833, 1.023 },
		},
		HeadTop = {
			bone = "Body",
			offset = { 0, 0.62, 0.5 },
			rest = { 0, 1.52, 0.5 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.001, 0.147, 0.94 },
			rest = { -0.001, 1.047, 0.94 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.821, 0.091 },
			rest = { 0, 1.721, 0.091 },
		},
		TailTip = {
			bone = "Tail2",
			offset = { 0, 0.897, 2.018 },
			rest = { 0, 2.947, 0.118 },
		},
		Stinger = {
			bone = "Tail2",
			offset = { 0, 0.897, 2.018 },
			rest = { 0, 2.947, 0.118 },
		},
		ClawL = {
			bone = "ClawL",
			offset = { 0.729, 0.095, 1.389 },
			rest = { 0.995, 1.101, 2.34 },
		},
		ClawR = {
			bone = "ClawR",
			offset = { -0.729, 0.095, 1.389 },
			rest = { -0.995, 1.101, 2.34 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.069 },
			rest = { 0, 0, 0.069 },
		},
	},
	Hornet = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.072, 0.668 },
			rest = { 0, 2.348, 1.168 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.49, 0.24 },
			rest = { 0, 2.91, 0.74 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, 0.39, -0.073 },
			rest = { 0.001, 2.69, -0.073 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.001, -0.194, -0.09 },
			rest = { 0.001, 2.106, -0.09 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0, -0.752, 0.561 },
			rest = { 0, 0.151, -0.778 },
		},
		Stinger = {
			bone = "Tail",
			offset = { 0, -0.752, 0.561 },
			rest = { 0, 0.151, -0.778 },
		},
		ClawL = {
			bone = "LegL",
			offset = { 0.344, -1.472, -0.63 },
			rest = { 0.544, 0.528, -0.61 },
		},
		ClawR = {
			bone = "LegR",
			offset = { -0.344, -1.472, -0.63 },
			rest = { -0.544, 0.528, -0.61 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.09 },
			rest = { 0, 0, -0.09 },
		},
	},
	Crab = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.325, 0.405 },
			rest = { 0, 1.275, 1.005 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.8, -0.45 },
			rest = { 0, 2.4, 0.15 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.009, 0.371, 0.417 },
			rest = { 0.009, 1.671, 0.317 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.488, 0.239 },
			rest = { 0, 1.788, 0.139 },
		},
		ClawL = {
			bone = "ClawL",
			offset = { 0.451, -0.014, 1.424 },
			rest = { 1.24, 1.361, 1.959 },
		},
		ClawR = {
			bone = "ClawR",
			offset = { -1.157, 2.034, 1.276 },
			rest = { -1.9, 3.499, 1.771 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.39 },
			rest = { 0, 0, -0.39 },
		},
	},
	Piranha = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.045, 0.739 },
			rest = { 0, 2.145, 1.539 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.82, 0.15 },
			rest = { 0, 2.92, 0.95 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.011, 0.33, 0.259 },
			rest = { 0.011, 2.43, 0.259 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.185, -0.317 },
			rest = { 0, 2.285, -0.317 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0, 1.035, -1.145 },
			rest = { 0, 3.235, -2.445 },
		},
		ClawL = {
			bone = "PelvicL",
			offset = { 0.162, -0.205, -0.402 },
			rest = { 0.411, 1.026, -0.303 },
		},
		ClawR = {
			bone = "PelvicR",
			offset = { -0.173, -0.205, -0.394 },
			rest = { -0.411, 1.027, -0.303 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.317 },
			rest = { 0, 0, -0.317 },
		},
	},
	Spider = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.258, 0.223 },
			rest = { 0, 1.442, 1.023 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.43, -0.3 },
			rest = { 0, 2.13, 0.5 },
		},
		Chest = {
			bone = "Body",
			offset = { 0, -0.289, 0.928 },
			rest = { 0, 1.211, 1.378 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.058, -0.403 },
			rest = { 0, 1.558, 0.047 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.329, -1.69, 0.453 },
			rest = { 1.293, 0.03, 2.28 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.329, -1.69, 0.453 },
			rest = { -1.293, 0.03, 2.28 },
		},
		Spinner = {
			bone = "Abdomen",
			offset = { -0.019, 0.766, -2.137 },
			rest = { -0.019, 2.616, -2.187 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.802 },
			rest = { 0, 0, 0.802 },
		},
	},
	Porcupine = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.085, 0.717 },
			rest = { 0, 0.865, 1.437 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.49, 0.28 },
			rest = { 0, 1.44, 1 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.014, 0.571, 0.037 },
			rest = { -0.014, 1.521, -0.113 },
		},
		HitCentre = {
			bone = "Body",
			offset = { -0.009, 0.509, 0.105 },
			rest = { -0.009, 1.459, -0.045 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.15, -0.694, -1.054 },
			rest = { 0.15, 0.156, -2.104 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.077, -0.301, 0.453 },
			rest = { 0.777, 0.019, 1.153 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.072, -0.301, 0.454 },
			rest = { -0.772, 0.019, 1.154 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.312 },
			rest = { 0, 0, 0.312 },
		},
	},
	Frog = {
		Mouth = {
			bone = "Body",
			offset = { 0, 2, 1.548 },
			rest = { 0, 2, 1.348 },
		},
		HeadTop = {
			bone = "Body",
			offset = { 0, 2.8, 0.94 },
			rest = { 0, 2.8, 0.74 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.004, 2.459, 1.189 },
			rest = { 0.004, 2.459, 0.989 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 1.408, 0.434 },
			rest = { 0, 1.408, 0.234 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.638, -1.374, 1.119 },
			rest = { 1.102, 0, 1.78 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.638, -1.374, 1.119 },
			rest = { -1.102, 0, 1.78 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.234 },
			rest = { 0, 0, 0.234 },
		},
	},
	Owl = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.362, 0.582 },
			rest = { 0, 2.602, 0.642 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.05, 0.06 },
			rest = { 0, 3.29, 0.12 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.001, 0.434, 0.632 },
			rest = { -0.001, 1.434, 0.532 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.917, -0.062 },
			rest = { 0, 1.917, -0.162 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0, -0.38, -0.511 },
			rest = { 0, 0.54, -1.111 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.102, -0.542, 0.125 },
			rest = { 0.462, 0.018, 0.325 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.102, -0.542, 0.125 },
			rest = { -0.462, 0.018, 0.325 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.325 },
			rest = { 0, 0, 0.325 },
		},
	},
	Mantis = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.168, 0.468 },
			rest = { 0, 2.967, 0.968 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.73, 0.04 },
			rest = { 0, 3.53, 0.54 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, -0.316, -0.478 },
			rest = { 0.001, 1.134, -0.478 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.598, -0.312 },
			rest = { 0, 2.048, -0.312 },
		},
		ClawL = {
			bone = "ScytheL",
			offset = { 0.993, -0.464, 1.05 },
			rest = { 1.061, 1.847, 1.387 },
		},
		ClawR = {
			bone = "ScytheR",
			offset = { -0.993, -0.464, 1.05 },
			rest = { -1.061, 1.847, 1.387 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.297 },
			rest = { 0, 0, -0.297 },
		},
	},
	Cobra = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.258, 0.842 },
			rest = { 0, 3.208, 0.722 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.783, 0.443 },
			rest = { 0, 3.733, 0.323 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.017, 2, 0.32 },
			rest = { -0.017, 2, 0 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.159, 1.764, 0.099 },
			rest = { 0.159, 1.764, -0.221 },
		},
		TailTip = {
			bone = "Tail",
			offset = { -2.038, -0.18, 1.441 },
			rest = { -0.738, 0, 1.011 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.221 },
			rest = { 0, 0, -0.221 },
		},
	},
	Shark = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.372, 0.723 },
			rest = { 0, 2.922, 1.023 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.06, 0.2 },
			rest = { 0, 3.61, 0.5 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.001, 1.104, 0.309 },
			rest = { -0.001, 2.354, 0.259 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.517, -0.333 },
			rest = { 0, 1.767, -0.383 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.12, -1.387, -1.458 },
			rest = { 0.036, 0.08, -2 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.922, -0.89, 0.727 },
			rest = { 1.206, 1.402, 0.886 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.922, -0.89, 0.727 },
			rest = { -1.205, 1.402, 0.886 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.485 },
			rest = { 0, 0, 0.485 },
		},
	},
	Raptor = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.58, 0.9 },
			rest = { 0, 2.58, 1.58 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.08, 0.52 },
			rest = { 0, 3.08, 1.2 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.002, 0.373, 0.501 },
			rest = { 0.002, 2.123, 0.301 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.065, -0.006 },
			rest = { 0, 1.815, -0.206 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0, 0.23, -1.741 },
			rest = { 0, 2.365, -2.463 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.12, -0.627, 0.433 },
			rest = { 0.42, 1.173, 1.133 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.12, -0.627, 0.433 },
			rest = { -0.42, 1.173, 1.133 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.206 },
			rest = { 0, 0, 0.206 },
		},
	},
	Bat = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.09, 0.656 },
			rest = { 0, 1.94, 0.956 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.69, 0.2 },
			rest = { 0, 2.54, 0.5 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.006, 0.67, 0.41 },
			rest = { 0.006, 1.62, 0.31 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.834, 0.317 },
			rest = { 0, 1.784, 0.217 },
		},
		ClawL = {
			bone = "ShinL",
			offset = { -0.136, -0.597, 0.497 },
			rest = { 0.531, 0.036, 0.47 },
		},
		ClawR = {
			bone = "ShinR",
			offset = { 0.135, -0.597, 0.497 },
			rest = { -0.532, 0.036, 0.47 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.47 },
			rest = { 0, 0, 0.47 },
		},
	},
	Jellyfish = {
		Mouth = {
			bone = "Body",
			offset = { 0, 0.307, 0.808 },
			rest = { 0, 2.907, 0.808 },
		},
		HeadTop = {
			bone = "Body",
			offset = { 0, 1.37, 0 },
			rest = { 0, 3.97, 0 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.005, 0.045, 0.91 },
			rest = { 0.005, 2.645, 0.91 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.001, -0.605, -0.262 },
			rest = { 0.001, 1.995, -0.262 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.286, -1.923, -0.78 },
			rest = { 0.346, 0.32, -0.774 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.285, -1.922, -0.786 },
			rest = { -0.345, 0.321, -0.779 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.262 },
			rest = { 0, 0, -0.262 },
		},
	},
	Wolf = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.345, 0.875 },
			rest = { 0, 2.295, 1.725 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.97, 0.4 },
			rest = { 0, 2.92, 1.25 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, 0.366, 0.751 },
			rest = { 0.001, 1.816, 0.701 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.156, -0.094 },
			rest = { 0, 1.606, -0.144 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0, -0.113, -1.349 },
			rest = { 0, 1.507, -2.349 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.623, 0.274 },
			rest = { 0.4, 0.037, 0.874 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.623, 0.274 },
			rest = { -0.4, 0.037, 0.874 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.105 },
			rest = { 0, 0, 0.105 },
		},
	},
	Panther = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.1, 0.968 },
			rest = { 0, 1.45, 1.918 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.45, 0.55 },
			rest = { 0, 2, 1.5 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.003, 0.176, 0.381 },
			rest = { 0.003, 1.676, 0.281 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.133, 0.057 },
			rest = { 0, 1.633, -0.043 },
		},
		TailTip = {
			bone = "Tail",
			offset = { -0.046, 1.745, -0.143 },
			rest = { 0, 3.267, -1.348 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { -0.017, -0.58, 0.382 },
			rest = { 0.413, 0.02, 1.222 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0.023, -0.58, 0.382 },
			rest = { -0.407, 0.02, 1.222 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.211 },
			rest = { 0, 0, 0.211 },
		},
	},
	Angel = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.215, 0.409 },
			rest = { 0, 3.315, 0.459 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.74, 0.01 },
			rest = { 0, 3.84, 0.06 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.002, 0.238, 0.324 },
			rest = { -0.002, 2.238, 0.324 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.448, -0.319 },
			rest = { 0, 2.448, -0.319 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.445, -2.287, 0.754 },
			rest = { 0.939, 0.463, 0.769 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.539, -0.8, 0.409 },
			rest = { -1.033, 1.95, 0.423 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.319 },
			rest = { 0, 0, -0.319 },
		},
	},
	Demon = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.17, 0.5 },
			rest = { 0, 3.12, 0.65 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.67, 0.12 },
			rest = { 0, 3.62, 0.27 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, 0.43, 0.388 },
			rest = { 0.001, 2.18, 0.288 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.471, -0.338 },
			rest = { 0, 2.221, -0.438 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.608, 0.549, -1.045 },
			rest = { 1.691, 2.092, -1.382 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.432, -1.22, 0.806 },
			rest = { 1.062, 1.248, 0.801 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.432, -1.22, 0.806 },
			rest = { -1.062, 1.248, 0.801 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.08 },
			rest = { 0, 0, -0.08 },
		},
	},
	Worm = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.27, 1.135 },
			rest = { 0, 2.72, 1.285 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.17, 0.451 },
			rest = { 0, 3.62, 0.601 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.001, 1.773, 0.585 },
			rest = { -0.001, 1.773, 0.035 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 2.044, 0.2 },
			rest = { 0, 2.044, -0.35 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.133, 1.3, -1.065 },
			rest = { 0, 1.3, -2.158 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.35 },
			rest = { 0, 0, -0.35 },
		},
	},
	Mammoth = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.125, 0.949 },
			rest = { 0, 2.625, 1.769 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.9, 0.36 },
			rest = { 0, 3.4, 1.18 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.006, 0.432, 0.517 },
			rest = { 0.006, 2.432, 0.317 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, -0.104, 0.394 },
			rest = { 0, 1.896, 0.194 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0, -0.852, -0.518 },
			rest = { 0, 1.26, -1.923 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.791, 0.112 },
			rest = { 0.6, 0.029, 0.772 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.791, 0.112 },
			rest = { -0.6, 0.029, 0.772 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.003 },
			rest = { 0, 0, -0.003 },
		},
	},
	Axolotl = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.145, 1.059 },
			rest = { 0, 1.445, 1.909 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.92, 0.47 },
			rest = { 0, 2.22, 1.32 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.028, 0.298, 0.33 },
			rest = { -0.028, 1.298, 0.43 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.158, 0.432, -0.138 },
			rest = { 0.158, 1.432, -0.038 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.757, 0.126, -1.264 },
			rest = { 1.756, 0.953, -1.871 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.057, -0.623, 0.513 },
			rest = { 0.937, 0.037, 1.133 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.071, -0.623, 0.511 },
			rest = { -0.951, 0.037, 1.131 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.422 },
			rest = { 0, 0, 0.422 },
		},
	},
	Yeti = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.045, 0.677 },
			rest = { 0, 2.445, 1.177 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.62, 0.24 },
			rest = { 0, 3.02, 0.74 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.033, 1.376, 0.194 },
			rest = { 0.033, 2.426, 0.094 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.793, 0.248 },
			rest = { 0, 1.843, 0.148 },
		},
		ClawL = {
			bone = "HandL",
			offset = { -0.111, -1.192, 0.847 },
			rest = { 1.365, 0.02, 1.017 },
		},
		ClawR = {
			bone = "HandR",
			offset = { 0.104, -1.176, 0.849 },
			rest = { -1.365, 0.02, 1.017 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.627 },
			rest = { 0, 0, 0.627 },
		},
	},
	Basilisk = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.585, 0.957 },
			rest = { 0, 2.285, 1.857 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.16, 0.52 },
			rest = { 0, 2.86, 1.42 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, 0.168, 0.416 },
			rest = { 0.001, 1.168, 0.316 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.152, 0.653, -0.042 },
			rest = { 0.152, 1.653, -0.142 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.844, -0.067, -0.179 },
			rest = { 1.863, 0.306, -1.133 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.168, -1.342, 0.368 },
			rest = { 1.268, 0.018, 1.268 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.166, -1.342, 0.369 },
			rest = { -1.266, 0.018, 1.269 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.127 },
			rest = { 0, 0, 0.127 },
		},
	},
	Kraken = {
		Mouth = {
			bone = "Body",
			offset = { 0, 0.862, 0.852 },
			rest = { 0, 1.862, 0.652 },
		},
		HeadTop = {
			bone = "Body",
			offset = { 0, 2.05, -0.05 },
			rest = { 0, 3.05, -0.25 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.004, 0.501, 1.017 },
			rest = { 0.004, 1.501, 0.817 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.936, -0.171 },
			rest = { 0, 1.936, -0.371 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.371 },
			rest = { 0, 0, -0.371 },
		},
	},
	Minotaur = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.195, 0.807 },
			rest = { 0, 3.245, 0.957 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.77, 0.37 },
			rest = { 0, 3.82, 0.52 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.058, 0.309, 0.494 },
			rest = { -0.058, 2.109, 0.374 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.471, 0.275 },
			rest = { 0, 2.271, 0.155 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.246, -1.232, -0.403 },
			rest = { 0.239, 0.565, -0.783 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.438, -1.972, 0.234 },
			rest = { 1.338, 0.978, 0.214 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.4, -1.621, 0.315 },
			rest = { -1.3, 1.329, 0.295 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.189 },
			rest = { 0, 0, -0.189 },
		},
	},
	Griffin = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.405, 0.777 },
			rest = { 0, 2.705, 1.577 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.98, 0.34 },
			rest = { 0, 3.28, 1.14 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.006, 0.096, 0.551 },
			rest = { 0.006, 1.696, 0.451 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.275, -0.107 },
			rest = { 0, 1.875, -0.207 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.422, -0.35, -1.195 },
			rest = { 0.384, 1.238, -2.281 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.031, -0.157, 0.218 },
			rest = { 0.421, 0.013, 0.938 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.03, -0.157, 0.218 },
			rest = { -0.42, 0.013, 0.938 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.118 },
			rest = { 0, 0, 0.118 },
		},
	},
	Hydra = {
		Mouth = {
			bone = "Head",
			offset = { 0, 1.775, 0.899 },
			rest = { 0, 3.275, 1.349 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 2.3, 0.5 },
			rest = { 0, 3.8, 0.95 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.004, 0.31, 0.26 },
			rest = { 0.004, 1.31, -0.04 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.996, -0.071 },
			rest = { 0, 1.996, -0.371 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.878, -0.346, -0.894 },
			rest = { 1.769, 0.277, -1.753 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.132, -0.73, 0.473 },
			rest = { 1.232, -0.05, 0.923 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.132, -0.73, 0.473 },
			rest = { -1.232, -0.05, 0.923 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.233 },
			rest = { 0, 0, 0.233 },
		},
	},
	Kitsune = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.45, 0.768 },
			rest = { 0, 2.55, 1.518 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1, 0.35 },
			rest = { 0, 3.1, 1.1 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.014, 0.659, 0.777 },
			rest = { -0.014, 2.259, 0.777 },
		},
		HitCentre = {
			bone = "Body",
			offset = { -0.02, 0.419, -0.211 },
			rest = { -0.02, 2.019, -0.211 },
		},
		TailTip = {
			bone = "TailM",
			offset = { 0.12, 2.572, -0.904 },
			rest = { 0.12, 4.1, -1.9 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { -0.01, -0.683, 0.242 },
			rest = { 0.3, -0.023, 0.822 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0.01, -0.683, 0.242 },
			rest = { -0.3, -0.023, 0.822 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.122 },
			rest = { 0, 0, 0.122 },
		},
	},
	Manticore = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.3, 0.768 },
			rest = { 0, 2.35, 1.618 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.85, 0.35 },
			rest = { 0, 2.9, 1.2 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.01, 0.272, 0.53 },
			rest = { 0.01, 2.022, 0.43 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.362, -0.056 },
			rest = { 0, 2.112, -0.156 },
		},
		TailTip = {
			bone = "Tail3",
			offset = { 0, -0.749, 1.408 },
			rest = { 0, 3.131, 0.208 },
		},
		Stinger = {
			bone = "Tail3",
			offset = { 0, -0.749, 1.408 },
			rest = { 0, 3.131, 0.208 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.698, 0.491 },
			rest = { 0.5, 0.022, 1.111 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.698, 0.491 },
			rest = { -0.5, 0.022, 1.111 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.257 },
			rest = { 0, 0, 0.257 },
		},
	},
	Dragon = {
		Mouth = {
			bone = "Head",
			offset = { 0, 1.115, 0.989 },
			rest = { 0, 3.315, 1.639 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.64, 0.59 },
			rest = { 0, 3.84, 1.24 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, 0.058, 1.178 },
			rest = { 0.001, 1.508, 0.978 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.071, 0.717, 0.002 },
			rest = { 0.071, 2.167, -0.198 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 2.146, -0.749, -0.719 },
			rest = { 2.044, 0.316, -1.627 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.698, 0.503 },
			rest = { 0.53, -0.058, 1.063 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.698, 0.503 },
			rest = { -0.53, -0.058, 1.063 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.258 },
			rest = { 0, 0, 0.258 },
		},
	},
	Unicorn = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.75, 0.77 },
			rest = { 0, 3, 1.62 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.25, 0.39 },
			rest = { 0, 3.5, 1.24 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.039, 0.252, 0.615 },
			rest = { 0.039, 2.052, 0.715 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.305, -0.215 },
			rest = { 0, 2.105, -0.115 },
		},
		TailTip = {
			bone = "Tail",
			offset = { -0.058, -1.119, -0.758 },
			rest = { -0.058, 0.816, -1.908 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.937, 0.08 },
			rest = { 0.33, 0.013, 0.68 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.691, -0.201 },
			rest = { -0.33, 0.349, 0.719 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.075 },
			rest = { 0, 0, -0.075 },
		},
	},
	Phoenix = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.295, 0.549 },
			rest = { 0, 2.795, 0.949 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.82, 0.15 },
			rest = { 0, 3.32, 0.55 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.001, 0.436, 0.656 },
			rest = { -0.001, 1.736, 0.556 },
		},
		HitCentre = {
			bone = "Body",
			offset = { -0.002, 0.896, -0.459 },
			rest = { -0.002, 2.196, -0.559 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.568, -0.34, -1.69 },
			rest = { 1.568, 0.78, -2.15 },
		},
		ClawL = {
			bone = "ShinL",
			offset = { -0.085, -0.594, 0.378 },
			rest = { 0.33, -0.028, 0.297 },
		},
		ClawR = {
			bone = "ShinR",
			offset = { 0.087, -0.593, 0.375 },
			rest = { -0.33, -0.028, 0.297 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.297 },
			rest = { 0, 0, 0.297 },
		},
	},
	Cerberus = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.825, 0.995 },
			rest = { 0, 2.975, 1.695 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.45, 0.52 },
			rest = { 0, 3.6, 1.22 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.001, 0.38, 0.526 },
			rest = { -0.001, 2.18, 0.376 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.135, 0.213 },
			rest = { 0, 1.935, 0.063 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.212, 1.379, -0.718 },
			rest = { 0.157, 3.068, -2.04 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.697, 0.518 },
			rest = { 0.53, 0.023, 1.038 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.697, 0.518 },
			rest = { -0.53, 0.023, 1.038 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.169 },
			rest = { 0, 0, 0.169 },
		},
	},
	Thunderbird = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.28, 0.558 },
			rest = { 0, 2.83, 0.978 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.83, 0.14 },
			rest = { 0, 3.38, 0.56 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.002, 0.468, 0.575 },
			rest = { 0.002, 1.768, 0.425 },
		},
		HitCentre = {
			bone = "Body",
			offset = { -0.003, 0.857, -0.045 },
			rest = { -0.003, 2.157, -0.195 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0, -0.648, -1.157 },
			rest = { 0, 0.589, -1.617 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.032, -0.685, 0.244 },
			rest = { 0.352, 0.015, 0.244 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.032, -0.685, 0.244 },
			rest = { -0.352, 0.015, 0.244 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.244 },
			rest = { 0, 0, 0.244 },
		},
	},
	Wyvern = {
		Mouth = {
			bone = "Head",
			offset = { 0, 1.3, 1 },
			rest = { 0, 3.42, 1.42 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.8, 0.62 },
			rest = { 0, 3.92, 1.04 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.001, 0.188, 0.895 },
			rest = { -0.001, 1.738, 0.545 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.625, 0.119 },
			rest = { 0, 2.175, -0.231 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.888, -0.839, -0.815 },
			rest = { 1.796, 0.504, -1.512 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.045, -0.909, 0.22 },
			rest = { 0.605, 0.011, 0.3 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.045, -0.909, 0.22 },
			rest = { -0.605, 0.011, 0.3 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.3 },
			rest = { 0, 0, 0.3 },
		},
	},
	Reaper = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.27, 0.75 },
			rest = { 0, 3.22, 0.9 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.02, 0.18 },
			rest = { 0, 3.97, 0.33 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.007, 0.153, 0.68 },
			rest = { 0.007, 1.553, 0.58 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.499, 0.825, 0.289 },
			rest = { 0.499, 2.225, 0.189 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.568, -2.429, 0.646 },
			rest = { 1.11, 0.061, 0.746 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.503, -0.832, 1.451 },
			rest = { -1.034, 1.672, 1.616 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.189 },
			rest = { 0, 0, 0.189 },
		},
		WeaponTip = {
			bone = "ArmL",
			offset = { 0.411, 1.899, 0.242 },
			rest = { 0.953, 4.389, 0.342 },
		},
		WeaponGrip = {
			bone = "ArmL",
			offset = { 0.491, -1.482, 0.463 },
			rest = { 1.033, 1.008, 0.563 },
		},
	},
	Prismstag = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.785, 0.761 },
			rest = { 0, 2.705, 1.501 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.26, 0.4 },
			rest = { 0, 3.18, 1.14 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.034, 0.31, 0.495 },
			rest = { -0.034, 1.91, 0.445 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.659, 0.217 },
			rest = { 0, 2.259, 0.167 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.084, 0.495, -0.484 },
			rest = { 0.047, 2.354, -1.456 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.713, 0.07 },
			rest = { 0.28, 0.007, 0.62 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.713, 0.07 },
			rest = { -0.28, 0.007, 0.62 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.06 },
			rest = { 0, 0, -0.06 },
		},
	},
	Shardback = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.045, 0.965 },
			rest = { 0, 1.015, 1.825 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.58, 0.49 },
			rest = { 0, 1.64, 1.35 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, 0.535, 0.472 },
			rest = { 0.001, 1.585, 0.272 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.331, 0.489, -0.026 },
			rest = { 0.331, 1.539, -0.226 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.588, -0.672, -0.798 },
			rest = { 1.881, 0.321, -1.927 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.057, -0.58, 0.194 },
			rest = { 0.837, 0.02, 0.794 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.057, -0.58, 0.194 },
			rest = { -0.837, 0.02, 0.794 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.004 },
			rest = { 0, 0, 0.004 },
		},
	},
	Golem = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.075, 0.635 },
			rest = { 0, 2.825, 1.335 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.7, 0.16 },
			rest = { 0, 3.45, 0.86 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.003, 0.925, 0.524 },
			rest = { 0.003, 2.225, 0.424 },
		},
		HitCentre = {
			bone = "Body",
			offset = { -0.015, 0.562, 0.231 },
			rest = { -0.015, 1.862, 0.131 },
		},
		ClawL = {
			bone = "HandL",
			offset = { 0.08, -1.154, 0.2 },
			rest = { 1.58, 0.026, 0.62 },
		},
		ClawR = {
			bone = "HandR",
			offset = { -0.08, -1.18, 0.2 },
			rest = { -1.58, 0, 0.62 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.487 },
			rest = { 0, 0, 0.487 },
		},
	},
	Glasswing = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.04, 0.56 },
			rest = { 0, 1.74, 0.86 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.46, 0.18 },
			rest = { 0, 2.24, 0.48 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, 0.001, -0.206 },
			rest = { 0.001, 1.501, -0.306 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.476, -0.127 },
			rest = { 0, 1.976, -0.227 },
		},
		ClawL = {
			bone = "ForeL",
			offset = { 0.143, -0.292, 0.397 },
			rest = { 0.343, 1.088, 0.697 },
		},
		ClawR = {
			bone = "ForeR",
			offset = { -0.143, -0.292, 0.397 },
			rest = { -0.343, 1.088, 0.697 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.274 },
			rest = { 0, 0, -0.274 },
		},
	},
	Qilin = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.935, 0.819 },
			rest = { 0, 2.955, 1.559 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.46, 0.42 },
			rest = { 0, 3.48, 1.16 },
		},
		Chest = {
			bone = "Body",
			offset = { 0, 0.282, 0.428 },
			rest = { 0, 2.032, 0.328 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.39, 0.014 },
			rest = { 0, 2.14, -0.086 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.257, 0.881, -1.107 },
			rest = { 0.222, 2.726, -2.162 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.81, 0.08 },
			rest = { 0.32, 0.01, 0.68 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.81, 0.08 },
			rest = { -0.32, 0.01, 0.68 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.06 },
			rest = { 0, 0, -0.06 },
		},
	},
	Haloray = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.065, 0.339 },
			rest = { 0, 2.055, 1.059 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.46, -0.06 },
			rest = { 0, 2.58, 0.66 },
		},
		Chest = {
			bone = "Body",
			offset = { 0, -0.045, 0.421 },
			rest = { 0, 2.055, 0.421 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.375, -0.408 },
			rest = { 0, 2.475, -0.408 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.892, -0.124, -1.224 },
			rest = { 0.875, 2.018, -2.179 },
		},
		ClawL = {
			bone = "FinL",
			offset = { 1.743, 0.714, -0.43 },
			rest = { 2.193, 2.834, -0.38 },
		},
		ClawR = {
			bone = "FinR",
			offset = { -1.743, 0.714, -0.43 },
			rest = { -2.193, 2.834, -0.38 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.408 },
			rest = { 0, 0, -0.408 },
		},
	},
	Sunscarab = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.025, 0.435 },
			rest = { 0, 1.195, 1.335 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.6, -0.04 },
			rest = { 0, 1.82, 0.86 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.001, 0.422, 0.318 },
			rest = { -0.001, 1.572, 0.218 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.79, 0.076 },
			rest = { 0, 1.94, -0.024 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.267, -1.086, 0.715 },
			rest = { 1.247, 0.034, 1.695 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.268, -1.086, 0.715 },
			rest = { -1.248, 0.034, 1.695 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.202 },
			rest = { 0, 0, -0.202 },
		},
	},
	Orbweaver = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.138, 0.092 },
			rest = { 0, 1.462, 1.142 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.55, -0.43 },
			rest = { 0, 2.15, 0.62 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.005, 0.326, 0.151 },
			rest = { 0.005, 1.876, 0.771 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.542, -0.604 },
			rest = { 0, 2.092, 0.016 },
		},
		TailTip = {
			bone = "Tail",
			offset = { -0.347, 2.263, -0.675 },
			rest = { -0.347, 4.163, -2.275 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.378, -1.77, 0.45 },
			rest = { 1.415, 0.02, 2.307 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { -0.378, -1.77, 0.45 },
			rest = { -1.415, 0.02, 2.307 },
		},
		Spinner = {
			bone = "Abdomen",
			offset = { 0.002, 0.398, -1.809 },
			rest = { 0.002, 2.198, -1.759 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.791 },
			rest = { 0, 0, 0.791 },
		},
	},
	Moonmoth = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.02, 0.608 },
			rest = { 0, 1.87, 0.958 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.57, 0.19 },
			rest = { 0, 2.42, 0.54 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.018, 0.077, 0.22 },
			rest = { 0.018, 1.577, 0.12 },
		},
		HitCentre = {
			bone = "Body",
			offset = { -0.009, 0.629, -0.032 },
			rest = { -0.009, 2.129, -0.132 },
		},
		ClawL = {
			bone = "ForeL",
			offset = { 0.3, -0.566, 0.966 },
			rest = { 0.56, 0.754, 1.266 },
		},
		ClawR = {
			bone = "ForeR",
			offset = { -0.3, -0.566, 0.966 },
			rest = { -0.56, 0.754, 1.266 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.405 },
			rest = { 0, 0, -0.405 },
		},
	},
	Skyserpent = {
		Mouth = {
			bone = "Head",
			offset = { -0.02, 0.025, 0.797 },
			rest = { -0.68, 2.925, 1.957 },
		},
		HeadTop = {
			bone = "Head",
			offset = { -0.02, 0.6, 0.36 },
			rest = { -0.68, 3.5, 1.52 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.312, 0.76, 0.509 },
			rest = { -0.312, 2.26, 0.809 },
		},
		HitCentre = {
			bone = "Body",
			offset = { -0.04, 1.069, 0.23 },
			rest = { -0.04, 2.569, 0.53 },
		},
		TailTip = {
			bone = "Tail3",
			offset = { -0.488, -1.289, -0.51 },
			rest = { 0.792, 1.191, -1.33 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.38, -0.27, 0.948 },
			rest = { 0.263, 1.518, 1.742 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.452, -0.488, 0.285 },
			rest = { -0.907, 1.31, 0.777 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.53 },
			rest = { 0, 0, 0.53 },
		},
	},
	Starwhale = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.12, 1.177 },
			rest = { 0, 2.32, 2.077 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.945, 0.55 },
			rest = { 0, 3.145, 1.45 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.04, 0.706, 1.456 },
			rest = { 0.04, 2.456, 1.456 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.637, -0.012 },
			rest = { 0, 2.387, -0.012 },
		},
		TailTip = {
			bone = "Tail",
			offset = { -1.224, 0.593, -0.452 },
			rest = { -1.224, 2.934, -2.216 },
		},
		ClawL = {
			bone = "FinL",
			offset = { 1.284, -0.85, -0.258 },
			rest = { 1.956, 0.997, 0.209 },
		},
		ClawR = {
			bone = "FinR",
			offset = { -1.284, -0.85, -0.258 },
			rest = { -1.956, 0.996, 0.209 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.012 },
			rest = { 0, 0, -0.012 },
		},
	},
	Moonbear = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.045, 0.785 },
			rest = { 0, 2.595, 1.335 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.67, 0.31 },
			rest = { 0, 3.22, 0.86 },
		},
		Chest = {
			bone = "Body",
			offset = { -0.004, 1.286, 0.484 },
			rest = { -0.004, 2.536, 0.234 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.472, 0.42 },
			rest = { 0, 1.722, 0.17 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.048, 0.155, -0.38 },
			rest = { 0.048, 1.455, -1.26 },
		},
		ClawL = {
			bone = "HandL",
			offset = { -0.103, -1.236, 0.983 },
			rest = { 1.402, 0.009, 1.116 },
		},
		ClawR = {
			bone = "HandR",
			offset = { 0.103, -1.236, 0.983 },
			rest = { -1.402, 0.009, 1.116 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.714 },
			rest = { 0, 0, 0.714 },
		},
	},
	Leviathan = {
		Mouth = {
			bone = "Head",
			offset = { -0.15, 0.286, 0.862 },
			rest = { 0, 3.336, 0.962 },
		},
		HeadTop = {
			bone = "Head",
			offset = { -0.15, 0.886, 0.406 },
			rest = { 0, 3.936, 0.506 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.019, 1.382, 0.362 },
			rest = { 0.019, 1.382, 0.062 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.057, 2.27, 0.085 },
			rest = { 0.057, 2.27, -0.215 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.013, 0.04, 1.414 },
			rest = { 1.013, 0.34, 1.114 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.215 },
			rest = { 0, 0, -0.215 },
		},
	},
	Singularity = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.185, 0.517 },
			rest = { 0, 3.085, 0.417 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.76, 0.08 },
			rest = { 0, 3.66, -0.02 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.003, -0.049, 0.587 },
			rest = { 0.003, 2.051, 0.387 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.002, 0.042, 0.296 },
			rest = { 0.002, 2.142, 0.096 },
		},
		TailTip = {
			bone = "TailM",
			offset = { 0, -1.35, -0.5 },
			rest = { 0, 0.37, -1.22 },
		},
		ClawL = {
			bone = "HandL",
			offset = { 0.539, -0.807, 0.659 },
			rest = { 2.039, 1.213, 1.079 },
		},
		ClawR = {
			bone = "HandR",
			offset = { -0.539, -0.807, 0.659 },
			rest = { -2.039, 1.213, 1.079 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.096 },
			rest = { 0, 0, 0.096 },
		},
	},
	Sentinel = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.18, 0.418 },
			rest = { 0, 3.63, 0.418 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.73, 0 },
			rest = { 0, 4.18, 0 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.001, 0.451, 0.313 },
			rest = { 0.001, 2.451, 0.263 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.225, 0.05 },
			rest = { 0, 2.225, 0 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.627, -2.651, 0.536 },
			rest = { 1.727, 0.069, 0.536 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.627, -2.651, 0.536 },
			rest = { -1.727, 0.069, 0.536 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.08 },
			rest = { 0, 0, 0.08 },
		},
		WeaponGrip = {
			bone = "ArmR",
			offset = { -0.424, -2.554, 0.599 },
			rest = { -1.524, 0.166, 0.599 },
		},
	},
	Quasar = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.38, 0.914 },
			rest = { 0, 2.53, 1.614 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.03, 0.42 },
			rest = { 0, 3.18, 1.12 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.015, 0.036, 0.274 },
			rest = { 0.015, 1.936, 0.174 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.328, 0.141 },
			rest = { 0, 2.228, 0.041 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.038, 0.018, -0.648 },
			rest = { 0.038, 2.118, -1.648 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.763, 0.227 },
			rest = { 0.4, 0.037, 0.727 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.763, 0.227 },
			rest = { -0.4, 0.037, 0.727 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.056 },
			rest = { 0, 0, 0.056 },
		},
	},
	Ouroboros = {
		Mouth = {
			bone = "Ring",
			offset = { -0.996, 1.448, 0.551 },
			rest = { -0.996, 3.428, 0.551 },
		},
		HeadTop = {
			bone = "Ring",
			offset = { -0.996, 2.173, 0 },
			rest = { -0.996, 4.153, 0 },
		},
		Chest = {
			bone = "Hub",
			offset = { 0, 0, 0 },
			rest = { 0, 1.98, 0 },
		},
		HitCentre = {
			bone = "Hub",
			offset = { -0.147, 0.205, 0.001 },
			rest = { -0.147, 2.185, 0.001 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.001 },
			rest = { 0, 0, 0.001 },
		},
	},
	Chronowyrm = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.7, 1.298 },
			rest = { 0, 2.55, 1.918 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1.25, 0.88 },
			rest = { 0, 3.1, 1.5 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.005, 0.046, 0.709 },
			rest = { 0.005, 1.496, 0.509 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, 0.401, 0.339 },
			rest = { 0, 1.851, 0.139 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 1.9, 0.65, -0.12 },
			rest = { 1.9, 2.15, -1.24 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0, -0.575, 0.364 },
			rest = { 0.58, 0.025, 0.864 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0, -0.575, 0.364 },
			rest = { -0.58, 0.025, 0.864 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0.094 },
			rest = { 0, 0, 0.094 },
		},
	},
	Worldroot = {
		Mouth = {
			bone = "Head",
			offset = { 0, -0.055, 0.677 },
			rest = { 0, 2.545, 1.177 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.52, 0.24 },
			rest = { 0, 3.12, 0.74 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.046, 1.177, 0.182 },
			rest = { 0.046, 2.527, -0.018 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.003, 0.654, 0.008 },
			rest = { 0.003, 2.004, -0.192 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.075, -1.285, -0.981 },
			rest = { 0.075, 0.095, -1.601 },
		},
		ClawL = {
			bone = "ArmL",
			offset = { 0.61, -2.224, 0.8 },
			rest = { 1.59, 0.336, 0.82 },
		},
		ClawR = {
			bone = "ArmR",
			offset = { -0.616, -2.224, 0.796 },
			rest = { -1.596, 0.336, 0.816 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.068 },
			rest = { 0, 0, -0.068 },
		},
	},
	Null = {
		Mouth = {
			bone = "Head",
			offset = { 0, -1.005, 0.779 },
			rest = { 0, 2.345, 0.779 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 0.02, 0 },
			rest = { 0, 3.37, 0 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.032, 0.032, 0.625 },
			rest = { 0.032, 2.582, 0.625 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0, -0.296, 0 },
			rest = { 0, 2.254, 0 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, 0 },
			rest = { 0, 0, 0 },
		},
	},
	Glitch = {
		Mouth = {
			bone = "Head",
			offset = { 0, 0.312, 1.123 },
			rest = { 0, 2.712, 1.973 },
		},
		HeadTop = {
			bone = "Head",
			offset = { 0, 1, 0.6 },
			rest = { 0, 3.4, 1.45 },
		},
		Chest = {
			bone = "Body",
			offset = { 0.058, 0.474, 0.621 },
			rest = { 0.058, 2.424, 0.521 },
		},
		HitCentre = {
			bone = "Body",
			offset = { 0.05, -0.05, 0.097 },
			rest = { 0.05, 1.9, -0.003 },
		},
		TailTip = {
			bone = "Tail",
			offset = { 0.166, 1.788, -1.089 },
			rest = { 0.166, 3.788, -2.239 },
		},
		ClawL = {
			bone = "ShinL1",
			offset = { 0.04, -0.135, 0.225 },
			rest = { 0.46, 0.005, 0.945 },
		},
		ClawR = {
			bone = "ShinR1",
			offset = { 0.02, -0.14, 0.24 },
			rest = { -0.4, 0, 0.96 },
		},
		FeetCentre = {
			bone = "Root",
			offset = { 0, 0, -0.044 },
			rest = { 0, 0, -0.044 },
		},
	},
}

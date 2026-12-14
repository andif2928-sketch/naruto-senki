#pragma once
#include "GenericShinobi.hpp"

class SasukeHebi : public GenericShinobi
{
public:
	float getAttackReach(bool front) override
	{
		if (_state == State::NATTACK)
			return front ? MIN(145.0f, getDrawnAttackReach(true) - _attackRangeX - 8.0f) : 0.0f;
		if (_state == State::SATTACK && _currentActionSlot == 2)
		{
			// The opening uppercut uses reversed art (setFlipped). Its strike
			// lies on the negative side of the frame until the aerial follow-up.
			const float left = getDrawnAttackReach(false) - _attackRangeX;
			const float right = getDrawnAttackReach(true) - _attackRangeX;
			if (left > right && right < 55.0f)
				return front ? 0.0f : 68.0f;
			if (!front) return 0.0f;
			// Only the final flame extends beyond melee range.
			return right > 180.0f ? right - 14.0f : MIN(right, 84.0f);
		}
		return GenericShinobi::getAttackReach(front);
	}
};

#pragma once
#include "GenericShinobi.hpp"

class Hiruko : public GenericShinobi
{
public:
	float getAttackReach(bool front) override
	{
		const float drawn = getDrawnAttackReach(front);
		if (_state == State::NATTACK)
			return MIN(drawn, front ? 76.0f : 32.0f);
		return MIN(drawn, front ? 190.0f : 72.0f);
	}
};

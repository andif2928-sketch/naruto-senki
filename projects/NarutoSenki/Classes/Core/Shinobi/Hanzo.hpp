#pragma once
#include "GenericShinobi.hpp"

/**
 * Hanzo of the Salamander — imported from Ninja Pixel 4 via `narsen import`.
 * Own class for player and COM; AI follows the data-driven GenericShinobi profile.
 */
class Hanzo : public GenericShinobi
{
public:
	float getAttackReach(bool front) override
	{
		if (_state == State::SATTACK && _currentActionSlot == 2)
			return MAX(0.0f, getDrawnAttackReach(front) - _attackRangeX);
		return GenericShinobi::getAttackReach(front);
	}
};

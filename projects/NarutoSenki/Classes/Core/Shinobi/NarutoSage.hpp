#pragma once
#include "Core/Shinobi/GenericShinobi.hpp"

// Skin of NarutoKuramaLink (select SKIN on the Naruto card). Data-driven AI from AiProfiles.h.
class NarutoSage : public GenericShinobi
{
public:
	CREATE_FUNC(NarutoSage)

	float getAttackReach(bool front) override
	{
		if (_state == State::SATTACK && (_currentActionSlot == 1 || _currentActionSlot == 3))
		{
			// S1 transitions from hand-sized orbs to the expanding impact.
			// S3 has long decorative trails beyond the fist and foot.
			const float extent = getDrawnAttackReach(front) - _attackRangeX;
			// Allow the leading shockwave on punches and kicks, without extending rear hits.
			const float wave = (_currentActionSlot == 3 && front) ? 26.0f : 0.0f;
			return MIN(extent, _attackRangeX + wave);
		}
		// Only the opening Rasengan sequence uses the 450 x 335 clone canvas.
		if (_state == State::OATTACK && getContentSize().width == 450 && getContentSize().height == 335)
			return front ? MAX(0.0f, getDrawnAttackReach(true) - _attackRangeX - 12.0f) : 0.0f;
		return GenericShinobi::getAttackReach(front);
	}
};

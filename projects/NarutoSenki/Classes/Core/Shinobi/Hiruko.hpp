#pragma once
#include "GenericShinobi.hpp"

class Hiruko : public GenericShinobi
{
public:
	float getAttackReach(bool front) override
	{
		const bool waterWave = _state == State::SATTACK && _currentActionSlot == 2;
		if (_state == State::NATTACK || waterWave)
		{
			if (!front) return 0.0f;
			// End of the visible water, rush, kick and final slash at each contact.
			// The transparent mist beyond these points varies by over 100 px.
			struct Contact { const char *name; float reach; };
			static const Contact basic[] = {
				{"Hiruko_NAttack_03", 276}, {"Hiruko_NAttack_04", 273},
				{"Hiruko_NAttack_05", 275}, {"Hiruko_NAttack_06", 268},
				{"Hiruko_NAttack_09", 183}, {"Hiruko_NAttack_10", 186},
				{"Hiruko_NAttack_11", 196}, {"Hiruko_NAttack_15", 134},
				{"Hiruko_NAttack_16", 148}, {"Hiruko_NAttack_21", 150},
				{"Hiruko_NAttack_25", 285}, {"Hiruko_NAttack_26", 314},
			};
			// S2 faces the target. Ignore stray bubbles beyond the water front.
			static const Contact wave[] = {
				{"Hiruko_Skill02_02", 400}, {"Hiruko_Skill02_03", 428},
				{"Hiruko_Skill02_04", 417}, {"Hiruko_Skill02_05", 402},
				{"Hiruko_Skill02_08", 361}, {"Hiruko_Skill02_09", 423},
				{"Hiruko_Skill02_10", 423}, {"Hiruko_Skill02_11", 437},
			};
			const Contact *contacts = waterWave ? wave : basic;
			const size_t count = waterWave ? sizeof(wave) / sizeof(*wave) : sizeof(basic) / sizeof(*basic);
			for (size_t i = 0; i < count; ++i)
			{
				const auto &contact = contacts[i];
				auto *frame = getSpriteFrame(string(contact.name));
				if (frame && isFrameDisplayed(frame)) return contact.reach;
			}
			return waterWave ? 360.0f : 76.0f;
		}
		if (_state == State::SATTACK && _currentActionSlot == 3)
		{
			// Follow the expanding sphere without including its trailing dust.
			if (!front) return 0.0f;
			const float edge = getDrawnAttackReach(true) - _attackRangeX;
			return MIN(284.0f, MAX(205.0f, edge - 196.0f));
		}
		if (_state == State::OATTACK) return front ? 410.0f : 210.0f;
		if (_state == State::O2ATTACK) return front ? 550.0f : 72.0f;
		return MIN(getDrawnAttackReach(front), front ? 190.0f : 72.0f);
	}
};

#pragma once
#include "GenericShinobi.hpp"

/**
 * KonohamaruAdult — Sarutobi Konohamaru (Boruto era), package "Konohamaru Adult" by Asep Permadi
 * (slot Kisame, imported with ./narsen import). Own class (player and COM); AI is the data-driven
 * GenericShinobi profile.
 *
 * Kit (Resources/Unit/Ninja/KonohamaruAdult/KonohamaruAdult.xml):
 *   skill01 Rasengan charge-dash; skill02 Katon fire stream; skill03 Katon blast + shadow clone
 *   (Mon KonohamaruAdultFakeKisame, behaviour FakeKisame, firing Projectiles KonohamaruAdultSlash /
 *   KonohamaruAdultSmoke) and the kunai trap (Mon KonohamaruAdultStream, behaviour Stream);
 *   skill04 ougi 1 toad summon water stream; skill05 ougi 2 Big Ball Rasengan (setOugis).
 */
class KonohamaruAdult : public GenericShinobi
{
public:
	float getAttackReach(bool front) override
	{
		// The 351px S1 canvas includes a long trail behind the caster.
		// Exclude the glow around the orb and let the impact expand with the art.
		if (_state == State::SATTACK && _currentActionSlot == 1)
			return front ? MAX(0.0f, getDrawnAttackReach(true) - _attackRangeX - 16.0f) : 0.0f;
		return GenericShinobi::getAttackReach(front);
	}
};

#pragma once
#include "MonCommon.hpp"

// The three drawing offsets accumulate to -93px. Keep collisions on the cast lane.
class NarutoRikudouRasengan : public OffsetAttackMonster
{
public:
	CREATE_FUNC(NarutoRikudouRasengan);

	void onSpawn(CharacterBase *caster) override
	{
		_laneY = caster->getAttackBoxPosition().y;
		if (getName() == "NarutoRikudouSansyoBlue")
			spawnWithOffset(caster, 48, -30, false);
		else if (getName() == "NarutoRikudouSansyoGreen")
			spawnWithOffset(caster, 144, -31, false);
		else
			spawnWithOffset(caster, 240, -32, false);
	}

	Vec2 getAttackBoxPosition() override
	{
		// Explosion art is centered about 240px behind its anchor.
		auto *frame = displayFrame();
		const float dx = frame ? frame->getOffset().x : 0.0f;
		return Vec2(getPositionX() + (_isFlipped ? -dx : dx), _laneY);
	}

	float getAttackExtentHalfWidth() override
	{
		auto *frame = displayFrame();
		return frame ? frame->getRect().size.width / 2 : OffsetAttackMonster::getAttackExtentHalfWidth();
	}

private:
	float _laneY = 0.0f;
};

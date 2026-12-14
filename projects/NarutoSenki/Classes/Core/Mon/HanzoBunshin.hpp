#pragma once
#include "MonCommon.hpp"

class HanzoBunshin : public CustomSpawnMonster
{
public:
	CREATE_FUNC(HanzoBunshin);

	// The explosion is centered on the clone, not the full 288 px canvas.
	float getAttackReach(bool) override { return 116.0f; }

protected:
	void setAI(float dt) override
	{
		if (_state == State::DEAD || _state == State::NATTACK)
			return;

		_remaining -= dt;
		float nearest = 360.0f * 360.0f;
		bool found = false;
		Vec2 direction;
		for (auto *hero : getGameLayer()->_CharacterArray)
		{
			if (!hero || hero->getGroup() == getGroup() || hero->getState() == State::DEAD ||
				!hero->_isVisable || hero->_isInvincible)
				continue;
			const float y = hero->_originY ? hero->_originY : hero->getPositionY();
			const Vec2 delta = Vec2(hero->getPositionX(), y) - getPosition();
			const float distance = delta.x * delta.x + delta.y * delta.y;
			if (distance <= nearest)
			{
				nearest = distance;
				direction = delta;
				found = true;
			}
		}

		if (_remaining <= 0.0f || (found && nearest <= 52.0f * 52.0f))
		{
			unschedule(schedule_selector(CharacterBase::setAI));
			attack(NAttack);
		}
		else if (found)
			walk(direction.getNormalized());
		else
			idle();
	}

private:
	float _remaining = 4.0f;
};

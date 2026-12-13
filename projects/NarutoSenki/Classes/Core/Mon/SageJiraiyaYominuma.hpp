#pragma once
#include "MonCommon.hpp"

class SageJiraiyaYominuma : public CustomSpawnMonster
{
public:
	CREATE_FUNC(SageJiraiyaYominuma);

	void onSpawn(CharacterBase *caster) override
	{
		setPosition(Vec2(caster->getPositionX() + (caster->_isFlipped ? -48 : 48), caster->getPositionY() - 4));
		// Keep the swamp's collision frame and damage ticks, hide the stray tile.
		setVisible(false);
		attack(NAttack);
		getGameLayer()->addChild(this, -5000);
	}
};

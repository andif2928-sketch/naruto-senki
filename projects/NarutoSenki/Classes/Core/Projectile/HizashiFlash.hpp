#pragma once
#include "Bullet.hpp"

// The white transition is local to the caster. Keep its XML lifecycle intact.
class HizashiFlash : public Bullet
{
public:
	CREATE_FUNC(HizashiFlash);

	void onSpawn(CharacterBase *caster) override
	{
		Bullet::onSpawn(caster);
		setVisible(caster->isOwnedByLocalPlayer());
	}
};

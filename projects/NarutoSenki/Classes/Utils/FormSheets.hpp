#pragma once
#include "Utils/Cocos2dxHelper.hpp"
#include <functional>
namespace formsheets
{
	// Calls fn(plistPath) for every sheet of `hero`, in loader order.
	inline void forEachCharSheet(const string &hero, const std::function<void(const string &)> &fn)
	{
		auto fu = FileUtils::sharedFileUtils();
		auto shards = [&](const string &suffix) {
			for (int i = 2; i <= 60; ++i)
			{
				auto path = format("Unit/Ninja/{}/{}{}_{}.plist", hero, hero, suffix, i);
				if (!fu->isFileExist(path))
					break;
				fn(path);
			}
		};
		for (const auto &path : {format("Unit/Ninja/{}/{}.plist", hero, hero),
								 format("Unit/Ninja/{}/{}_Skill.plist", hero, hero)})
		{
			if (fu->isFileExist(path))
				fn(path);
		}
		shards("");
		shards("_Skill");
		for (const auto &suffix : {"_Skill2.plist", "_Skill_2.plist"})
		{
			auto path = format("Unit/Ninja/{}/{}{}", hero, hero, suffix);
			if (fu->isFileExist(path))
				fn(path);
		}
		shards("_Skill2");
		shards("_Skill_2");
	}
} // namespace formsheets

# Search & Trade Artifacts

[Subscribe on Steam](https://steamcommunity.com/sharedfiles/filedetails/?id=2962238514)

**New feature: Search by name!** You can now search for artifacts by name when finding, buying, or selling them. CK3 doesn't support this, so it relies on a hack and may sometimes return wrong results, see [Searching for Artifacts](#searching-for-artifacts).

## Overview

With this mod, you can search for artifacts, buy them from other characters, and sell them to other characters. The game doesn't have an artifact trading system, so this mod adds one. Since such a system would not be usable without advanced artifact filtering and sorting, it adds an "artifact finder" as well.

Vanilla only lets you destroy artifacts for gold, and only common and masterwork ones, with no actual trading. Furthermore, you can *always* get rid of your artifacts, which undermines the realism.

This mod adds what is missing, and more. The system is balanced so that it does not offer significant advantages to the player. The AI will use it as well, initiating, accepting, or rejecting buy and sell interactions based on a comprehensive estimation of the artifact's usefulness and significance.

The base artifact prices in this mod are mainly determined by the artifact's *quality and wealth* (hidden properties that determine rarity), and roughly correspond to the destroy prices. Actual trades are settled at slightly different prices that also depend on the AI greed of the accepting party. Tribal characters demand and offer lower prices. The player can never sell or destroy an artifact at a price higher than the one they bought it, since AI sellers include a "profit margin" when selling to the player.

When buying and selling artifacts, the AI acceptance is influenced by multiple factors. Besides the artifact rarity compared to that of other relevant artifacts, they include the artifact's durability, its uniqueness, is it equippable and beneficial to the character, is it unwanted or cursed, the character's claims or special relationship to the artifact, the artifact's price, and the character's wealth. In addition, the AI will never offer to pay more than their *short-term budget*, and will only sell if the other party offers enough gold to pay the full price.

For added realism and better performance, not all characters are valid buyers or sellers. By default, these are characters in the same and neighboring realms, and foreign rulers within a dynamic trading range depending on rank. This can be adjusted via a game rule.

In case you don't like artifact trading for some reason, you can disable the trading part via a game rule.

This mod replaces the vanilla **Sell Artifact** interaction of merchant rulers with its own, which works in the same way for all characters. If artifact trading is disabled, the vanilla interaction is available again.

To enable searching for artifacts, this mod adds a **Find Artifact** button in the bottom-center area of the screen. Its exact position can be configured via a game rule.

This mod also substantially improves the vanilla **Destroy Artifact** interaction:

* All rulers can now destroy also Famed and Illustrious artifacts.
* The destroy price (and piety for Aniconist rulers) is influenced by the artifact's durability.
* The AI decision-making is much more sophisticated and consistent with buying and selling.

In the "Roads to Power" DLC, CK3 added buying and selling artifacts by landless adventurers as part of the **Visit Holding** decision event chain. This mod substantially improves upon this feature as well:

* Artifact prices are consistent and based on the above criteria, instead of being somewhat based on rarity but otherwise random.
* Adventurers and peddlers can only buy artifacts if they can afford them.
* Artifacts can be bought in all holding types above a certain prosperity level or settlement size (configurable via game rule), or with certain districts. Their quality and wealth (and therefore rarity and price) depend on the prosperity level as well.
* Artifacts sold by merchants are still better on average, but in a more balanced way. They will be destroyed or replaced after some time if not bought.
* AI landless adventurers will regularly buy and sell artifacts as well.
* Merchant rulers can also buy and sell artifacts while visiting holdings, and AI merchant rulers will regularly do so as well.

Since the original vanilla event chain can't be changed without a significant compatibility sacrifice, this mod disables the artifact trading options in the vanilla chain and adds an entirely new chain, reachable via a new option of the **Visit Holding** decision of both landless adventurers and merchant rulers.

These improvements are enabled by default but can also be disabled via game rules.

## Compatibility

The current version is compatible with CK3 1.21. If you are still on CK3 1.20.x, use [version 0.18.1](https://github.com/pharaox/artifact_trade/releases/download/0.18.1/search_and_trade_artifacts-0.18.1.zip) instead.

This mod is compatible with all other mods, including total conversion mods such as AGOT and EK2, except for those few mods that modify the **Inventory** window or the **Destroy Artifact** or **Sell Artifact** interactions. If you use such mods, put this mod before them in the load order - you may lose the new **Inventory** window buttons or the **Destroy Artifact** improvements as a result, but everything else should work as expected. The new buttons are also available in the **Artifact Finder** window, so losing them in the **Inventory** window is no big deal.

This mod is now fully compatible with [A Game of Thrones](https://steamcommunity.com/sharedfiles/filedetails/?id=2962333032) with a compatibility patch, see [Links](#links).

This mod also supports changing its game rules mid-game with the [Gamerule Gadget](https://steamcommunity.com/sharedfiles/filedetails/?id=2826829936) mod.

I strongly recommend using also the [Unofficial Patch](https://steamcommunity.com/sharedfiles/filedetails/?id=2871648329) mod as it fixes many vanilla artifact issues. Put this mod after Unofficial Patch in the load order.

## Localization

This mod is currently available in English and Spanish (translated by @Ferchu). For other languages, it uses the original English text as a placeholder. Translations for other languages are available as separate mods, see [Links](#links).

## Searching for Artifacts

To search for artifacts, click on the round ring button in the lower middle portion of the screen. This opens the **Artifact Finder** window.

![Artifact Finder](https://steamuserimages-a.akamaihd.net/ugc/2047490891201303401/C4D77756FBBDFD1BB5EE2E3693F36131267D2287/?ima=fit)

This window is very similar to **Character Finder**. Without any filters, it contains a list of all artifacts in the game. You can filter artifacts by various criteria, including rarity, type, uniqueness, equipped or not, owned by you or not, claimed or not, etc. You can also sort artifacts by rarity, durability, type, or base price.

The **Owner Is Inside Diplomatic Range** filter lets you show all artifacts, or only those whose owners are inside or outside your diplomatic range. Artifacts enshrined in holy sites have no owner and are shown as outside. The filter defaults to All and can be combined with the other filters. It uses the game's diplomatic range, independently of the trading range and other conditions for valid buyers or sellers.

You can also search for artifacts by name. Enter any part of the name, e.g. "crown" or "sword of", and click **Search** or press Enter. The search works together with the other filters, and in all languages, with a few limitations:

* Accents matter, so "epee" doesn't find "Épée". The same applies to the curly apostrophes in French names.
* Upper and lower case don't matter, except for some letters with accents, e.g. the Polish "Ł".
* Only the beginning of the search text is checked: 32 English, 16 Russian, or about 10 Chinese, Japanese, or Korean characters.
* Some names contain a link, e.g. to a character. You can search for text before, inside, or after the link, but not for text that is partly inside it.
* Letters with accents and non-Latin characters may occasionally match similar ones by mistake, mostly in very short searches.

**Note:** Due to modding limitations, the **Artifact Finder** does not offer sorting artifacts by name, and the search doesn't update while you are typing.

## Buying and Selling Artifacts

To buy an artifact, open the **Inventory** window (or the **Artifact Finder** window) and click **Buy Artifacts**. This opens an artifact selection window similar to **Artifact Finder** that also allows you to select the artifact to be bought by clicking on it.

![Buy Artifacts](https://steamuserimages-a.akamaihd.net/ugc/2047490891201303383/22CB21BDC1D2071566C7741A8C68543AD1C33B98/?ima=fit)

When buying artifacts, the list contains only artifacts that can be bought at this time (there are valid sellers willing to sell them to you). Clicking on an artifact opens the **Buy Artifact** interaction, where you can review the interaction effects, the seller's price, and their reasons for accepting, and eventually buy the artifact.

![Buy Artifact](https://steamuserimages-a.akamaihd.net/ugc/2047490891201303392/317BA2D4D31D25DA426407690C8796488AA9F2D6/?ima=fit)

To sell an artifact, open the **Inventory** window (or the **Artifact Finder** window) and click **Sell Artifacts**. This again opens the artifact selection window so you can select the artifact to be sold.

![Sell Artifacts](https://steamuserimages-a.akamaihd.net/ugc/2047490891201303367/96686FBA77F0EC998D776DE7DF0C9399D155F2AB/?ima=fit)

When selling artifacts, the list contains only artifacts that are not equipped and can be sold at this time (there are valid buyers willing to buy them from you). Clicking on an artifact opens a character selection window to select a buyer.

![Sell Artifacts Choose Buyer](https://steamuserimages-a.akamaihd.net/ugc/2047490891201303374/B5ACFC59CE3771A791C91868E7AA8C0B8E350FA8/?ima=fit)

The list contains only valid buyers that are willing to buy the selected artifact. Buyers may offer different prices for the artifact, and will never offer more than their *short-term budget*. Since buyers can't be sorted by their bid prices, the list contains only a limited number of buyers offering the highest bid prices. This number is 5 by default and can be configured via a game rule.

After a buyer has been selected, clicking the button opens the **Sell Artifact** interaction, where you can review the effects and the buyer's reasons for accepting, and eventually sell the artifact.

![Sell Artifact](https://steamuserimages-a.akamaihd.net/ugc/2047490891201303378/309D444558B708CAE47B96AABA8773BC1744CE89/?ima=fit)

You can also initiate the **Buy Artifact** and **Sell Artifact** interactions directly by right-clicking on a character. However, not all characters are [valid buyers or sellers](#valid-buyers-and-sellers), or are willing to buy or sell an artifact, so these interactions could be hidden, disabled, or rejected. Initiating the interactions directly is still a good way to explore a particular character's reasons for rejecting a trade, or use a hook on a character if you have one.

### Artifact Prices

The *base artifact prices* in this mod correspond to the destroy prices in CK3 1.9. However, instead of being based on rarity, the formula used here is based on the artifact's *Quality and Wealth Average (QWA)*, two hidden properties with values from 0 to 100 that actually determine the rarity. The actual formula is:

* Determine QWA as `(quality + wealth) / 2`. If the artifact's rarity has been increased without changing these properties, e.g. by a curator while visiting a holding, QWA is increased to match the new rarity.
* Multiply by 2.5
* Multiply by `0.5 + 0.5 * (durability / max_durability)`
* If the artifact is unique, multiply by 3

Actual trades are settled at the *bid price* (buyer's price) if the initiating party is the seller, and the *ask price* (seller's price), if the initiating party is the buyer. These prices are calculated by multiplying the base price by several factors:

* The other party's greed: greedy characters ask for more and offer less, and generous characters ask for less and offer more. Prices are multiplied or divided by up to 1.1.
* Tribal, wanua, nomadic, or herder governments: characters with such governments both offer and demand lower prices to reflect their scarcity of gold and for consistency with other vanilla features. Prices are divided by 1.2 for each party of the trade that has such a government.
* Artisan experience: merchants with artisan experience get more favorable prices. Prices are divided by up to 1.1 when buying and multiplied by up to 1.1 when selling. Each 10 points of artisan experience add 0.01 to this number, up to 100 points. This is shown as *Buyer Artisan Experience* or *Seller Artisan Experience* in the price breakdown.
* The player's "profit margin": prices are multiplied by 1.1 if the player is the buyer, and divided by 1.1 if the player is the seller, no matter who initiates the trade.

All factors work in the same way in both directions, by multiplying or dividing the price by the same number. As a result, the player can't make a profit by buying an artifact and selling it back to the same character, or to another character in the same conditions. The player can only make a profit by finding good deals, for example by buying from generous or tribal characters and selling to others. This is done to prevent exploits, and to make it a bit more challenging for the player to use the trading system to their advantage.

For consistency with vanilla's **Destroy Artifact**, ask prices are never lower than the artifact destroy value.

### AI Willingness to Buy or Sell

When buying artifacts, the AI willingness or acceptance is influenced by multiple factors. One of the most important is the artifact's QWA compared to that of the worst artifact of the same type owned by the buyer that would still be equipped. For example, for helmets this would be the best helmet, since only one helmet can be equipped, and for trinkets this would be the 3rd best, since 3 trinkets can be equipped. Note that all equippable and beneficial artifacts are evaluated, no matter if actually equipped or not. Other factors include the artifact's durability as percentage value, its uniqueness, is it equippable and beneficial to the character, is it unwanted or cursed, the character's claims or special relationship to the artifact (dynast and a dynasty banner, etc.), the artifact's price, and the character's wealth. Artifacts that would be [reforged](#reforging-and-untradeable-artifacts) are evaluated as the artifact they would become.

When selling artifacts, the AI willingness or acceptance is influenced by similar factors, but working in the opposite direction, with some minor differences. The artifact's QWA is compared to that of the best artifact of the same type owned by the seller that would not be equipped. For example, for helmets this would be the 2nd best helmet owned by the seller, and for trinkets this would be the 4th best trinket.

In addition, the AI will never offer to pay more than their *short-term budget* (the portion of the AI's budget that can be used for short term purchases), and will only sell if the other party offers enough gold to pay the full price.

The artifact's QWA strongly correlates with rarity. When selling, you may find it quite hard to find buyers for common artifacts, and progressively easier for artifact of higher rarities. When buying, you may find it quite easy to find sellers for common artifacts, and progressively harder for artifact of higher rarities. You could spend a hook if you have one on a character to increase their willingness to buy or sell.

AI landless adventurers are somewhat more willing to trade artifacts. In addition, craftsmen are much more willing to sell, and peddlers are much more willing to buy, for consistency with their roles in the **Visit Holding** decision event chain. Craftsmen never buy artifacts, and peddlers never sell them. Other characters are very unwilling to sell an artifact that they bought in the last 2 years, or to buy back an artifact that they sold in the last 2 years.

AI characters are more willing to trade with merchants who have artisan experience, and less willing if they have artisan experience themselves: by 1 for each 10 points of artisan experience, up to 10.

AI rulers will regularly initiate buy and sell artifact interactions with other characters, and this will sometimes result in actual trades. By default, only AI merchants offer to buy or sell artifacts to the player. This can be changed via the **AI Trade Offers to Players** game rule, which has the settings **None**, **Merchants Only** (default), and **All Characters**.

### Artisan Experience and Acumen

Merchants gain artisan experience when buying or selling artifacts, the same as with vanilla's **Sell Artifact**: 1 point for each 20 gold of the price, up to 10 points per trade. When selling artifacts, merchants with the artisan company purpose also gain acumen equal to 10% of the price.

### Reforging and Untradeable Artifacts

As with vanilla's **Sell Artifact**, traded artifacts are reforged if their new owner can't use them:

* Creatures, curiosities, and library items become court or inventory artifacts if the buyer has no merchant company.
* Pedestal and small wall artifacts become trinkets, or curiosities for merchants, if the buyer has no royal court.

The interaction tooltip shows what the artifact is reforged into. Trading a creature also passes its menagerie story to a merchant buyer, or ends it otherwise.

Artifacts that are part of contracts, missions, or other features, such as escort contract artifacts, treasure maps, and tributes, can't be traded.

### Valid Buyers and Sellers

For added realism and also to improve performance on lower-end machines, whether a character is considered to be a valid buyer or seller is determined by the **Valid Buyers or Sellers** game rule. It has the following settings:

* **Same and Neighboring Realms**: Characters in the same and neighboring realms (less buyers or sellers, better performance and realism).
* **Within Trading Range**: Characters in the same and neighboring realms, and foreign rulers within a dynamic trading range depending on rank (smallest for counts, largest for emperors), measured as the distance between capitals. Landless adventurers have the smallest trading range, and merchant rulers the largest. If a character is traveling, their trading range is the smallest, and centered on their location, rather than their capital. This is the default setting.
* **All Characters**: All characters within diplomatic range (more buyers or sellers, worse performance and realism).

The AI uses a slightly different version of the above due to engine limitations.

Characters whose rite has the *Aniconism* or *Extinction of Dharma* tenet can't buy or sell artifacts at all. The same applies to characters who are imprisoned, or serving as a knight in an army. If this applies to you, the **Buy Artifacts** and **Sell Artifacts** buttons are disabled.

## Destroying Artifacts

The UI for destroying artifacts is not changed compared to vanilla. As before, you can use the interaction directly or via the **Inventory** and **Artifact Details** windows.

### AI Willingness to Destroy

The AI willingness to destroy an artifact is influenced by factors similar to those influencing its willingness to sell, with the following differences:

* They are quite reluctant to destroy Famed or Illustrious artifacts, and will almost never destroy unique artifacts.
* As an exception to the above, they will destroy almost anything if they are Aniconist.

## Performance

The **Buy Artifacts** and **Sell Artifacts** interactions might become slow if the number of characters that would accept them is large enough (hundreds). To avoid this, you can use the **Buy / Sell Artifacts Range** game rule to reduce the range these interactions use to look for characters.

## Links

* [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=2962238514)
* [AGOT Compatibility](https://steamcommunity.com/sharedfiles/filedetails/?id=3222480457)
* [Princes of Darkness Compatibility (by @fluffy heretic)](https://steamcommunity.com/sharedfiles/filedetails/?id=3108318083)
* [Russian Translation (by @Gordon_Wolfich)](https://steamcommunity.com/sharedfiles/filedetails/?id=3491541845)
* [Spanish Translation (by @Will1294)](https://steamcommunity.com/sharedfiles/filedetails/?id=2971143815)
* [Chinese Translation (by @無壹)](https://steamcommunity.com/sharedfiles/filedetails/?id=2903983628)
* [French Translation (by @Pata)](https://steamcommunity.com/sharedfiles/filedetails/?id=2976975086)
* [Korean Translation (by @Yankee)](https://steamcommunity.com/sharedfiles/filedetails/?id=3353861078)
* [German Translation (by @finallyciv)](https://steamcommunity.com/sharedfiles/filedetails/?id=3355568022)
* [Japanese Translation (by @gizocco)](https://steamcommunity.com/sharedfiles/filedetails/?id=3802098805)
* [GitHub Repository](https://github.com/pharaox/artifact_trade)

Thumbnail Source: [*Herr Dietmar von Aist* from Codex Manesse](https://commons.wikimedia.org/wiki/File:D_v_aist.jpg)

## Credits

* [Auction Off Artifact](https://steamcommunity.com/workshop/filedetails/?id=2747305366) for the original formula for artifact prices.
* [Advanced Character Search](https://steamcommunity.com/workshop/filedetails/?id=2346680183) for the approach used for filtering and sorting.

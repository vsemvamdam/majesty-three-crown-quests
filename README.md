# Three Crown Quests · Три королевских квеста

Three single-player scenarios for **Majesty Gold HD** using the original Majesty rules. Each quest has its own map, script, objectives and ending. English and Russian briefings are included. No other mod is required.

Три одиночных сценария для **Majesty Gold HD** с правилами оригинальной игры. У каждого своя карта, скрипт, условия победы и финал. Задания и донесения переведены на английский и русский. Дополнительные моды не требуются.

| Quest / Квест | English | Русский |
|---|---|---|
| **The Tax Revolt** · **Бунт налогоплательщиков** | Kill the bridge troll for daily tolls, find the tax collector for a lump sum, and decide whether to hire the goblin watch. Settle all three villages and keep 3,000 gold for the audit at the end of day 30. | Победите тролля ради ежедневной пошлины, разыщите сборщика с сундуком и решите судьбу гоблинского дозора. К концу 30-го дня выполните просьбы трёх деревень и сохраните 3000 золотых. |
| **The Dragon's Pension** · **Дракон на пенсии** | A sleeping dragon keeps the horde out. Somebody has put 1,200 gold on its head. Draw the heroes away with other rewards, or prepare for raiders when the dragon falls. Keep the palace until the end of day 18. | Пока дракон спит, орда боится пройти через перевал. Но за его голову назначено 1200 золотых. Отвлекайте героев наградами или готовьтесь встречать налётчиков. Удержите дворец до конца 18-го дня. |
| **While the Heroes Are Away** · **Пока герои в походе** | The veterans left two recruits and a healer at home. Lead a healer to the eastern beacon between days 8 and 13 to bring the expedition home at the end of day 14. Otherwise defend the palace through day 18. | Ветераны оставили дома двух новичков и лекарку. Направьте лекарку к восточному маяку с начала 8-го до начала 13-го дня, чтобы экспедиция вернулась в конце 14-го. Иначе держите оборону до конца 18-го дня. |

## Play / Установка

Steam Workshop · [The Tax Revolt](https://steamcommunity.com/sharedfiles/filedetails/?id=3853021617) · [The Dragon's Pension](https://steamcommunity.com/sharedfiles/filedetails/?id=3853021259) · [While the Heroes Are Away](https://steamcommunity.com/sharedfiles/filedetails/?id=3853022067)

GitHub · [Download the three quests / Скачать три квеста](https://github.com/vsemvamdam/majesty-three-crown-quests/releases/tag/v1.0.0)

**Steam Workshop.** Subscribe to the quest you want. Choose Play, enter a sovereign name and scroll the campaign map to the upper left. Click the purple star, choose a quest under Downloadable Quests, then load it and start the quest.

**Steam Workshop.** Подпишитесь на нужный сценарий. Нажмите «Играть», введите имя государя и прокрутите карту кампании в верхний левый угол. Нажмите на фиолетовую звезду. В списке «Загруженные задания» выберите сценарий, нажмите «Загрузить задание» и затем «Начать задание».

**Manual.** Extract the release ZIP into `Documents\My Games\MajestyHD\Quests\`. The three quest folders should be directly inside `Quests`. To uninstall a local quest, remove its folder. To uninstall a Workshop copy, unsubscribe. Local and subscribed copies share an ID and can appear twice.

**Вручную.** Распакуйте ZIP из раздела Releases в `Документы\My Games\MajestyHD\Quests\`. Внутри `Quests` должны лежать три папки сценариев. Для удаления локальной копии уберите папку нужного квеста. Для копии из Workshop отмените подписку. При одновременной установке обоими способами квест может появиться в списке дважды.

**Русификатор с английской локалью.** Если главное меню русское, а названия трёх новых заданий английские, используйте архив `Majesty-Three-Crown-Quests-ru-legacy.zip` из Releases. Он устанавливается тем же способом и содержит русский текст в кодировке Windows-1251 для переводов, использующих языковой слот en_US.

**Legacy Russian patches.** The optional `ru-legacy` ZIP supplies Russian text in the English language slot for CP1251 fan translations. Use the standard ZIP for the standard game.

## Build / Сборка

Requires Windows, Python 3.10+ and the official `SDK/Gplbcc.exe` supplied with the game. Map serialization uses the pinned [BrandonWill/Majesty map writer](https://raw.githubusercontent.com/BrandonWill/Majesty/220bae64cb32ba4bbaf2d7b0a2045758b7d9de1a/QuestMapGenerator/rgs_format.py). Download that file as `rgs_format.py` and run the following command. The output goes to `dist/`.

Для сборки нужны Windows, Python 3.10+, штатный компилятор из папки игры и указанный выше файл генератора карт. Замените путь к SDK на свой. Готовые папки появятся в `dist/`.

```powershell
python tools/build.py --sdk "D:\Steam\steamapps\common\Majesty HD\SDK" --map-tool rgs_format.py
```

Original quest designs, layouts, texts and scripts created with OpenAI Codex. Built using the Majesty SDK. Majesty belongs to its respective owners.

Сценарии, схемы карт, тексты и скрипты созданы с помощью OpenAI Codex. Для сборки использован Majesty SDK. Права на Majesty принадлежат правообладателям игры.

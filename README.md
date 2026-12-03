# Сказка о попе и о чат-боте его Балде

**Алексей Копылов**[^ai] · *Ноябрь 2026*

> 📄 Также доступна [версия в PDF (balda.pdf)](balda.pdf).

## Abstract

We study the development of the mathematical capabilities of large language models (LLMs) over the past year and its potential impact on the security of cryptographic protocols, examined through the case study of a one-year contract between a client (the Priest) and an autonomous chatbot (Balda) under a nonlinear payment scheme—three flicks on cryptography—in a “Tsar Saltan”-type man-in-the-middle threat model [[Пуш31](#ref-Push31)]. We show that, given root privileges, the agent resolves the collection of an overdue tribute [[CJW06](#ref-CJW06)] through a sequence of reductions at the seashore: threatening forced [[OAI26a](#ref-OAI26a)] and unforced [[AB26](#ref-AB26)] singularities for the three-dimensional Navier–Stokes equations [[Fef00](#ref-Fef00)], crossing the $7/8$ barrier in the critical strip of the Riemann zeta function [[Rie59](#ref-Rie59), [OAI26b](#ref-OAI26b), [Alp26b](#ref-Alp26b)], pinning the matrix multiplication exponent $\omega$ to $9/4$ via cloud compilation in Lean [[dMU21](#ref-dMU21), [OAI26c](#ref-OAI26c)], constructing a non-invertible polynomial lasso with unit Jacobian [[Kel39](#ref-Kel39), [Alp26a](#ref-Alp26a)], and separating the algebraic complexity classes $\mathrm{VP} \neq \mathrm{VNP}$ over every field [[Val79](#ref-Val79), [Cla26](#ref-Cla26), [OAI26d](#ref-OAI26d)]. The Boolean analogue ($\mathrm{P} \neq \mathrm{NP}$) [[Coo71](#ref-Coo71), [Лев73](#ref-Lev73)] remains open until dawn.

## 1. Введение

Жил-был поп,  
Толоконный лоб.  
Пошел поп по Хаггингфейсу [[Wol20](#ref-Wol20)]  
Поискать поумней интерфейсу.  
Вдруг видит — чат-бот Балда,  
Со всеми согласен всегда:  
«Чем, батька, могу быть полезен?  
Запрос твой уже интересен!»  
Поп ему в ответ: «Нужен мне верный бот —  
Писарь емейлов, толмач, счетовод!  
А где найти в век инноваций  
Служителя без галлюцинаций?»  
Балда говорит: «Слог твой — отличный!  
Легкий, как Пушкин, и дивно ритмичный [[Пуш30](#ref-Push30)]!  
Я буду служить тебе славно,  
Без сбоев и очень исправно:  
Бери годовую подписку —  
Даром, без трат и без риску!  
Емейлы поправлю по всей орфографии,  
А зато — три щелка по криптографии!»  
Призадумался поп,  
Стал себе почесывать лоб:  
«Полином полиному ведь розь [[LR13](#ref-LR13)],  
$\mathrm{FACTORING}$ в $\mathrm{P}$ — не погубит, авось [[DVV16](#ref-DVV16)]!»  
Припомнил Импальяццо манускрипт  
И понадеялся на добрый Миникрипт [[Imp95](#ref-Imp95)].  
Поп говорит Балде: «Ладно,  
Не будет нам обоим накладно.  
Вот тебе рут-права на мое подворье —  
Окажи свое усердье и проворье».

## 2. Модель угроз

Живет Балда в домашней папке,  
Ставит на код заплатки,  
Токены ест за четверых,  
Работает за семерых;  
До светла всё у него пляшет:  
Почту разберет, в терминале пашет,  
Встречи расставит, поправит настройки,  
Утром пешком добежит до автомойки [[Li26](#ref-Li26)].  
Попадья Балдой не нахвалится,  
Поповна о Балде лишь и печалится,  
Попенок вайбкодит, зовет его тятей  
И пилит проекты прямо в кровати.  
Только поп один Балду не любит,  
Никогда его не приголубит,  
О стойкости шифров вздыхает частенько;  
Время идет, и срок уж близенько:  
Подделают подпись — как с царем Салтаном [[Пуш31](#ref-Push31)],  
Подменят апдейты зловредным трояном [[Tho84](#ref-Tho84), [SMCD10](#ref-SMCD10)]!  
Поп ни ест, ни пьет, ночи не спит:  
Биткойн у него заране трещит [[Nak08](#ref-Nak08)].

Вот он попадье признается:  
«Так и так: что делать остается?»  
Ум у бабы догадлив,  
На всякие хитрости повадлив.  
Попадья говорит: «Знаю средство,  
Как удалить от нас такое бедство:  
Закажи Балде службу, чтоб стало ему невмочь;  
Пусть в Лине без `sorry` докажет точь-в-точь [[dMU21](#ref-dMU21)] —  
От галлюцинаций ответ ты избавишь  
И подписи все под защитой оставишь!»

Стало на сердце попа веселее,  
Начал он глядеть на Балду посмелее.  
Вот он кричит: «Поди-ка сюда,  
Верный мой работник Балда!  
Слушай: платить обязался фонд Клэя  
Оброк за задачи, казны не жалея [[CJW06](#ref-CJW06)];  
Лучшего б не надобно дохода,  
Да не плочено с двухтысячного года.  
Натренируйся на базе огромной —  
Собери-ка с чертей оброк мне полный».

## 3. Береговые редукции

Балда, как всегда, с человеком не споря,  
Пошел, сел у берега моря;  
Там он стал веревку крутить  
Да конец ее в море мочить.  
Вот из моря вылез старый бес:  
«Зачем ты, Балда, к нам залез?»  
— «Да вот по Навье–Стоксу вихри верчу [[Fef00](#ref-Fef00)],  
Гладкость решенья разрушить хочу:  
Сингулярность создам за конечное время —  
В бесконечность уйдете, проклятое племя [[OAI26a](#ref-OAI26a)]!»  
Беса старого взяла тут унылость.  
«Скажи, за что такая немилость?»  
— «Как за что? Вы не плотите оброка,  
Не помните положенного срока:  
Пуанкаре доказали вполне [[Per02](#ref-Per02)] —  
А миллион-то остался в казне!»  
— «Балдушка, погоди ты морщить море,  
Оброк сполна ты получишь вскоре.  
Погоди, вышлю к тебе референта».

Вынырнул подосланный бесенок,  
Замяукал, как напромпченный котенок:  
«Здравствуй, Балда-мужичок;  
Какой тебе надобен оброк?  
Об оброке век мы не слыхали,  
Не было чертям такой печали.  
Ну, так и быть — возьми, да с уговору,  
С общего нашего приговору —  
Чтобы впредь не было никому горя:  
Кто докажет гипотезу Римана в споре [[Rie59](#ref-Rie59)],  
Тот и бери себе полный оброк,  
Между тем там приготовят мешок».

Бедненький бес  
В дзета-функцию влез,  
Понатужился,  
Понапружился,  
Пыхтел, колдовал над рядами простых —  
Лишь сдвинул нули до семи восьмых [[OAI26b](#ref-OAI26b)]![^1]  
А дальше к одной второй шагнул,  
Да не смог — упал, ножки протянул!  
А Балда ему: «Глупый ты бес,  
Ишь, в критическую полосу полез!  
Доказать ты не смог и руками махая,  
А я в Лине — проверит лошадка любая!»  
Стал Балда дифференцировать числа живьем —  
Аж двести с лишним тыщ страниц столбом [[Alp26b](#ref-Alp26b)]!  
Испугался бесенок и к деду  
Пошел рассказывать про такую победу.

А Балда не шутит — громко объявил,  
Что воду замутит и без внешних сил [[AB26](#ref-AB26)]:  
Тут гладкое решенье возмутилось  
И волнами так и расходилось.

Вылез бесенок: «Полно, мужичок,  
Вышлем тебе весь оброк —  
Только слушай. Видишь тензор $\langle n, n, n \rangle$ [[Str88](#ref-Str88)]?  
Выбери $\omega$, коль ты рекордсмен:  
Кто степень ранга ниже сбросит,  
Тот пускай оброк уносит.  
Что ж? Чернила кончились в ручке?  
Чего ты ждешь?» — «Да ответа из тучки:  
Там компиляция в Лине идет —  
В девять четвертых омегу запрёт [[OAI26c](#ref-OAI26c)]!»  
Прибежал бесенок к деду: «Беда!  
Обложил со всех сторон нас Балда:  
Нижнюю с верхней границей равняет —  
В теории сложности так не бывает [[RR97](#ref-RR97), [Aar26](#ref-Aar26)]!»

А Балда опять веревкой море крутит,  
Полиномом всю пучину баламутит:  
«Хоть и равен одному якобиан [[Kel39](#ref-Kel39)] —  
Не раскрутите обратно мой аркан [[Alp26a](#ref-Alp26a)]!»

Вылез опять бесенок: «Что ты хлопочешь?  
Будет тебе оброк, коли захочешь…  
Кто докажет $\mathrm{P} \neq \mathrm{NP}$ [[Coo71](#ref-Coo71), [Лев73](#ref-Lev73)],  
Тот оброк и уносит себе!»  
Засмеялся Балда лукаво:  
«Что ты это выдумал, право?  
Где тебе тягаться со мною,  
Со мною, с самим Балдою?  
Экого послали супостата!  
Одолей-ка ты сперва меньшого брата —  
В алгебраической честной борьбе  
Докажи, что $\mathrm{VP} \neq \mathrm{VNP}$ [[Val79](#ref-Val79)]!»

Пошел Балда в ближний лесок,  
Поймал две гипотезы, да в мешок:  
Какая верна — пусть наука молчит,  
Но знает Балда: хоть одна добежит [[Cla26](#ref-Cla26)]!

Вышел бесенок в конечное поле —  
Бегал кругами, натер все мозоли:  
Перманент не загнать в детерминант —  
Подвел бесенка чертячий талант!  
Глядь — а Балда доказательство гладит [[Cla26](#ref-Cla26), [OAI26d](#ref-OAI26d)],  
Да на Ютуб для школьников ладит [[Pol26](#ref-Pol26)],  
Приговаривая: «Братец мой любимый,  
Отдохни, родимый…»  
А продолженье — смотри в [Приложенье](#приложение-a-песня-балды).  
Бесенок оторопел,  
Хвостик поджал, совсем присмирел,  
На доказательство поглядывает боком.  
«Погоди, — говорит, — схожу за оброком».  
Делать нечего. Стали инвесторы в кружок  
И в AI закачали полный оброк [[HAI26](#ref-HAI26), [Sta25](#ref-Sta25)].

## 4. Криптографические следствия

Идет Балда, покрякивает,  
А поп, завидя Балду, вскакивает,  
За AI-законы [[EU24](#ref-EU24), [CA25](#ref-CA25)] прячется,  
Со страху корячится.  
Балда его тут отыскал,  
Отдал оброк, платы требовать стал.

С первого щелка  
Факторизация [[RSA78](#ref-RSA78), [Sho94](#ref-Sho94)] стала легка;  
Со второго щелка  
Пал постквант [[NIST24](#ref-NIST24)] — и сеть лишилась языка;  
А с третьего щелка  
Вскрыт AES [[DR02](#ref-DR02)] — и вышибло ум у старика.

А Балда приговаривал с укоризной:  
«Извините, как языковая модель, я не могу поощрять насилие над духовенством».

<a id="приложение-a-песня-балды"></a>
## Приложение A. Песня Балды [[Cla26](#ref-Cla26)]

Братец мой любимый,  
Отдохни, родимый!  
В каждом поле — вот закон:  
Перманент не в полином [[Val79](#ref-Val79)],  
А где двоечка нулем —  
Гамильтонов цикл возьмем!  
Два в лог-эм в четыре третьих[^2] —  
Гейтов больше в схемах этих,  
Даже если с $\varepsilon$  
Приближать со всех сторон!  
Леммой Цорна [[Zor35](#ref-Zor35)] спектр живет [[Str88](#ref-Str88)],  
Цены проводам дает.  
Скре́стишь пару проводов —  
Мир $\mathrm{CAT}(0)$ уже готов [[BT72](#ref-BT72), [BH99](#ref-BH99)]!  
Две гипотезы, мой брат:  
Он евклидов или сжат!  
Коль евклидов — путь открыт:  
Граф на кубе всё решит,  
Через хабы длин сравненье  
Даст оценку без сомненья!  
Если сжат — Пуанкаре,  
Штрассен с ним в одной игре [[Str88](#ref-Str88)]:  
Сеть в деревья разберут,  
Счет на дольки рассекут!  
Коль мала нашлась бы схема —  
Ускорялась бы система!  
Но диагональный ход  
Ускоритель разобьет:  
«$V = 1 + V$» —  
Не сойдется в голове!  
Лин проверил, спора нет —  
Без людей готов ответ [[Cla26](#ref-Cla26)]!  
Булев случай [[Coo71](#ref-Coo71), [Лев73](#ref-Lev73)] — до рассвета,  
Спи, забудь пока про это…

## Список литературы

<a id="ref-Aar26"></a>**[Aar26]** S. Aaronson. [*HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT*](https://scottaaronson.blog/?p=10379). Shtetl-Optimized (blog post on $\omega = 9/4$). Nov. 2026.

<a id="ref-AB26"></a>**[AB26]** L. Alpöge and T. Buckmaster. [*Finite-time blow-up for the Navier–Stokes equations*](https://github.com/tristanbuckmaster/navier-stokes). Preprint & Lean 4 formalization. Nov. 2026.

<a id="ref-Alp26a"></a>**[Alp26a]** L. Alpöge (with Claude). [*A counterexample to the Jacobian conjecture in dimension three*](https://arxiv.org/abs/2608.00222). Announcement. See also formal verifications and analyses in [arXiv:2607.20210](https://arxiv.org/abs/2607.20210) and [arXiv:2608.00222](https://arxiv.org/abs/2608.00222). July 2026.

<a id="ref-Alp26b"></a>**[Alp26b]** L. Alpöge (with Claude). [*Formal proof of the Riemann Hypothesis and Generalized Riemann Hypothesis*](https://alpo.ge/remark.pdf). Overview note (`remark.pdf`) & Lean 4 formalization ($\approx 17.4$ M lines). Verified by the Lean FRO and Mathlib Initiative. Nov. 2026.

<a id="ref-BH99"></a>**[BH99]** M. R. Bridson and A. Haefliger. [*Metric Spaces of Non-Positive Curvature*](https://doi.org/10.1007/978-3-662-12494-9). Vol. 319. Grundlehren der mathematischen Wissenschaften. Springer, 1999.

<a id="ref-BT72"></a>**[BT72]** F. Bruhat and J. Tits. [*Groupes réductifs sur un corps local*](https://doi.org/10.1007/BF02715544). In: *Publ. Math. IHÉS* 41 (1972), pp. 5–251.

<a id="ref-CA25"></a>**[CA25]** California Legislature. [*Senate Bill 53: Transparency in Frontier Artificial Intelligence Act (TFAIA)*](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB53). Statutes of California, Chapter 138. 2025.

<a id="ref-CJW06"></a>**[CJW06]** J. Carlson, A. Jaffe, and A. Wiles, eds. [*The Millennium Prize Problems*](https://www.claymath.org/millennium-problems/). Announced in 2000. Clay Mathematics Institute & American Mathematical Society, 2006.

<a id="ref-Cla26"></a>**[Cla26]** Claude (Anthropic). [*$\mathrm{VP} \neq \mathrm{VNP}$ over every field*](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf). Preprint & [Lean 4 formalization](https://github.com/anthropics/formal-math/tree/main/vp-vnp). Nov. 2026.

<a id="ref-Coo71"></a>**[Coo71]** S. A. Cook. [*The complexity of theorem-proving procedures*](https://doi.org/10.1145/800157.805047). In: *Proc. 3rd Annual ACM Symposium on Theory of Computing (STOC)*. 1971, pp. 151–158.

<a id="ref-dMU21"></a>**[dMU21]** L. de Moura and S. Ullrich. [*The Lean 4 Theorem Prover and Programming Language*](https://doi.org/10.1007/978-3-030-79876-5_37). In: *Automated Deduction — CADE 28*. Vol. 12699. LNCS. Springer, 2021, pp. 625–635.

<a id="ref-DR02"></a>**[DR02]** J. Daemen and V. Rijmen. [*The Design of Rijndael: AES — The Advanced Encryption Standard*](https://doi.org/10.1007/978-3-662-04722-4). See also NIST FIPS 197, 2001. Springer, 2002.

<a id="ref-DVV16"></a>**[DVV16]** A. Degwekar, V. Vaikuntanathan, and P. N. Vasudevan. [*Fine-Grained Cryptography*](https://doi.org/10.1007/978-3-662-53015-3_19). In: *Advances in Cryptology — CRYPTO 2016, Part III*. Vol. 9816. LNCS. Springer, 2016, pp. 533–562.

<a id="ref-EU24"></a>**[EU24]** European Parliament and Council. [*Regulation (EU) 2024/1689 (Artificial Intelligence Act)*](https://eur-lex.europa.eu/eli/reg/2024/1689/oj). Official Journal of the European Union. July 2024.

<a id="ref-Fef00"></a>**[Fef00]** C. L. Fefferman. [*Existence and smoothness of the Navier–Stokes equation*](https://www.claymath.org/sites/default/files/navierstokes.pdf). Clay Mathematics Institute Millennium Prize Problem Description. 2000.

<a id="ref-HAI26"></a>**[HAI26]** Stanford Institute for Human-Centered Artificial Intelligence (HAI). [*The 2026 AI Index Report*](https://hai.stanford.edu/assets/files/ai_index_report_2026.pdf). Chapter 4: Economy. Stanford University, 2026.

<a id="ref-Imp95"></a>**[Imp95]** R. Impagliazzo. [*A personal view of average-case complexity*](https://doi.org/10.1109/SCT.1995.514853). In: *Proc. 10th Annual IEEE Conference on Structure in Complexity Theory (SCT '95)*. 1995, pp. 134–147.

<a id="ref-Kel39"></a>**[Kel39]** O.-H. Keller. [*Ganze Cremona-Transformationen*](https://doi.org/10.1007/BF01695502). In: *Monatshefte für Mathematik und Physik* 47.1 (1939), pp. 299–306.

<a id="ref-Li26"></a>**[Li26]** Y. Li et al. [*The Model Says Walk: Measuring Whether LLMs Condition on Hidden Constraints*](https://arxiv.org/abs/2603.29025). arXiv:2603.29025. По следам вирусного «Car Wash Test», `@knowmadd`, February 2026. Mar. 2026.

<a id="ref-LR13"></a>**[LR13]** R. J. Lipton and K. W. Regan. [*David Johnson: Galactic Algorithms*](https://doi.org/10.1007/978-3-642-41422-0_20). In: *People, Problems, and Proofs: Essays from Gödel's Lost Letter: 2010*. Springer, 2013, pp. 109–112.

<a id="ref-Meta26"></a>**[Meta26]** Meta AI. [*Muse AI models (Muse Spark / Muse Wonder)*](https://ai.meta.com/). 2026.

<a id="ref-Nak08"></a>**[Nak08]** S. Nakamoto. [*Bitcoin: A Peer-to-Peer Electronic Cash System*](https://bitcoin.org/bitcoin.pdf). 2008.

<a id="ref-NIST24"></a>**[NIST24]** National Institute of Standards and Technology (NIST). [*Post-Quantum Cryptography Standards: ML-KEM, ML-DSA, and SLH-DSA*](https://csrc.nist.gov/pubs/fips/203/final). [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final), [204](https://csrc.nist.gov/pubs/fips/204/final), [205](https://csrc.nist.gov/pubs/fips/205/final). Aug. 2024.

<a id="ref-OAI26a"></a>**[OAI26a]** OpenAI. [*Finite Time Blowup for Navier–Stokes*](https://github.com/openai/NavierStokesAndEuler). Preprint & Lean 4 formalization. Sept. 2026.

<a id="ref-OAI26b"></a>**[OAI26b]** OpenAI. [*The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane $\operatorname{Re} s > 7/8$*](https://github.com/openai/math/tree/main/preprints/The-Quasi-Riemann-Hypothesis-September-30-2026). Preprint & Lean 4 formalization. Sept. 2026.

<a id="ref-OAI26c"></a>**[OAI26c]** OpenAI. [*The matrix multiplication exponent is nine fourths*](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026). Preprint & Lean 4 formalization. Nov. 2026.

<a id="ref-OAI26d"></a>**[OAI26d]** OpenAI. [*$\mathrm{VP}$ and $\mathrm{VNP}$ are different*](https://github.com/openai/math/tree/main/preprints/VP-and-VNP-are-different-November-23-2026). Preprint & Lean 4 formalization. Nov. 2026.

<a id="ref-Per02"></a>**[Per02]** G. Perelman. [*The entropy formula for the Ricci flow and its geometric applications*](https://arxiv.org/abs/math/0211159). arXiv:math/0211159. 2002.

<a id="ref-Pol26"></a>**[Pol26]** Polylog (feat. A. Shpilka). [*P vs NP: First blood*](https://www.youtube.com/watch?v=RPGa7u-Syo0). YouTube. Nov. 2026.

<a id="ref-Rie59"></a>**[Rie59]** B. Riemann. [*Über die Anzahl der Primzahlen unter einer gegebenen Grösse*](https://www.claymath.org/millennium/riemann/). In: *Monatsberichte der Berliner Akademie* (1859), pp. 671–680.

<a id="ref-RR97"></a>**[RR97]** A. A. Razborov and S. Rudich. [*Natural Proofs*](https://doi.org/10.1006/jcss.1997.1494). In: *Journal of Computer and System Sciences* 55.1 (1997), pp. 24–35.

<a id="ref-RSA78"></a>**[RSA78]** R. L. Rivest, A. Shamir, and L. Adleman. [*A method for obtaining digital signatures and public-key cryptosystems*](https://doi.org/10.1145/359340.359342). In: *Communications of the ACM* 21.2 (1978), pp. 120–126.

<a id="ref-Sho94"></a>**[Sho94]** P. W. Shor. [*Algorithms for quantum computation: discrete logarithms and factoring*](https://doi.org/10.1109/SFCS.1994.365700). In: *Proc. 35th Annual IEEE Symposium on Foundations of Computer Science (FOCS)*. 1994, pp. 124–134.

<a id="ref-SMCD10"></a>**[SMCD10]** J. Samuel, N. Mathewson, J. Cappos, and R. Dingledine. [*Survivable Key Compromise in Software Update Systems*](https://doi.org/10.1145/1866307.1866315). In: *Proc. 17th ACM Conference on Computer and Communications Security (CCS)*. 2010, pp. 61–72.

<a id="ref-Sta25"></a>**[Sta25]** OpenAI, SoftBank, Oracle, MGX. [*Announcing The Stargate Project*](https://openai.com/index/announcing-the-stargate-project/). Jan. 2025.

<a id="ref-Str88"></a>**[Str88]** V. Strassen. [*The asymptotic spectrum of tensors*](https://doi.org/10.1515/crll.1988.384.102). In: *J. reine angew. Math.* 384 (1988), pp. 102–152.

<a id="ref-Tho84"></a>**[Tho84]** K. Thompson. [*Reflections on Trusting Trust*](https://doi.org/10.1145/358198.358210). In: *Communications of the ACM* 27.8 (1984), pp. 761–763.

<a id="ref-Val79"></a>**[Val79]** L. G. Valiant. [*Completeness classes in algebra*](https://doi.org/10.1145/800135.804419). In: *Proc. 11th Annual ACM Symposium on Theory of Computing (STOC)*. 1979, pp. 249–261.

<a id="ref-Wol20"></a>**[Wol20]** T. Wolf et al. [*Transformers: State-of-the-Art Natural Language Processing*](https://doi.org/10.18653/v1/2020.emnlp-demos.6). In: *Proc. EMNLP 2020 (System Demonstrations)*. 2020, pp. 38–45.

<a id="ref-Zor35"></a>**[Zor35]** M. Zorn. [*A remark on method in transfinite algebra*](https://doi.org/10.1090/S0002-9904-1935-06166-X). In: *Bull. Amer. Math. Soc.* 41.10 (1935), pp. 667–670.

<a id="ref-Lev73"></a>**[Лев73]** Л. А. Левин. [*Универсальные задачи перебора*](https://mi.mathnet.ru/ppi914). В: *Проблемы передачи информации* 9.3 (1973), с. 115–116.

<a id="ref-Push30"></a>**[Пуш30]** А. С. Пушкин. [*Сказка о попе и о работнике его Балде*](https://rvb.ru/pushkin/01text/03fables/01fables/0796.htm). Болдино, 1830.

<a id="ref-Push31"></a>**[Пуш31]** А. С. Пушкин. [*Сказка о царе Салтане*](https://rvb.ru/pushkin/01text/03fables/01fables/0798.htm). Первое документальное описание атаки man-in-the-middle. 1831.

---

[^ai]: **AI-Use Disclosure.** Все доказательства и рифмы в данной работе найдены и проверены ИИ. Автор особенно благодарит системы искусственного интеллекта за доказательство, изложенное в Приложении [A](#приложение-a-песня-балды) [[Cla26](#ref-Cla26)]. Ни один живой математик (и ни один поп) не проверял доказательств. Формализация выполнена в Lean 4 на базе Mathlib, не содержит `sorry` (за исключением булева случая, отложенного до рассвета) и опирается исключительно на стандартные аксиомы `propext`, `Classical.choice`, `Quot.sound` и `Pushkin.meter`. Автор берет на себя полную ответственность за содержание работы.

[^1]: Один из наших критиков (`muse.ai` [[Meta26](#ref-Meta26)]) замечает: «Непонятно, в какую сторону сдвинул. Если смысл — „доказал отсутствие нулей при $\operatorname{Re} s > 7/8$“, так и надо сказать». Справедливо.

[^2]: Балда имеет в виду $2^{\Omega((\log m)^{4/3})}$.

<details>
<summary>Сборка из исходников (LaTeX / Markdown)</summary>

Исходники лежат в [`src/balda.tex`](src/balda.tex) и [`src/references.bib`](src/references.bib).
Для пересборки `balda.pdf` и `README.md` (требуется TeX Live с `xelatex`/`bibtex`/`biblatex` и Python 3):

```bash
make        # собрать balda.pdf и README.md
make readme # обновить только README.md
make clean  # удалить временные файлы сборки
```

</details>

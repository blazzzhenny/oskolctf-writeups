## Категория: Криптография
### Таск: Предательство Брута

```text
Предательство Брута

otojzfvyzhesleespnlpdlcntaspctddetwwtyfdptpgpyvyzhespylxpzqdzxpzyphszfdpdtezylcprfwlcmldtdlyoesptcylxptdozyefdpestdntaspcawpldp

В ответе укажите имя.

Пример: oskolctf{name}
```

### Анализ таска

В описании таска у нас имеется длинная текстовая строка с перемешанными символами. По названию таска можно понять, что использовался шифр цезаря. Также необходимо обратить внимание на формат ответа: требуется указать именно имя, которое мы узнаем после расшифровки.

### Решение таска

Для расшифровки воспользуемся [этим](https://cyberchef.org/) сервисом.

В первую очередь, нам необходимо определить сдвиг, чтобы получить осмысленный текст. Для этого воспользуемся инструментом **ROT13 Brute Force**:

![Поиск сдвига](../images/rot_13_brute_force.png)

Анализируем полученные данные и видим, что осмысленный текст получается при сдвиге 15. Зная это, воспользуемся инструментом **ROT13** и установим сдвиг 15:

![Осмысленный текст](../images/rot_13.png)

Получаем следующий текст:

```
didyouknowthatthecaesarcipherisstillinuseievenknowthenameofsomeonewhousesitonaregularbasisandtheirnameisdontusethiscipherplease
```

Вот и заветный флаг: ```oskolctf{dontusethiscipherplease}```
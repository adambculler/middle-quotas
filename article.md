# When an Even Split Costs You 342 Sets

Suppose you have 15 people and you’re making a list of possible committees. You can put as many committees on the list as you want, with one restriction. If you list a committee, you can’t list another one that includes everybody on it.

For example, if Ann, Bill and Carol are on your list as a committee of three, you can’t add those same three people plus David as a committee of four. You can list Ann, Bill, David and Ellen. Carol is missing, so the first committee isn’t contained in the second.

Mathematicians call a list like this an *antichain*.

Now suppose you’ve got to include at least 1,438 committees of seven and at least 1,438 committees of eight. How many other committees can you fit on the list?

You get credit for anything smaller than seven or bigger than eight. You get no extra credit for going over the minimum on sevens or eights.

## Where the 342 comes from

There’s a good reason to expect a tie between small committees and large ones. Take every committee on your list and replace it with the people you left off. A committee of seven becomes a committee of eight. A committee of six becomes a committee of nine. The new list still satisfies the rule, and the two minimums are the same.

So if you can fit 800 small committees and 600 large ones, you can also fit 600 small ones and 800 large ones. What you can’t do is average two lists and count on getting a valid list halfway between them.

If you insist on an even split, the best you can do is 830 small committees and 830 large ones. That’s 1,660.

Drop the even split and you can fit 2,002. To get all 2,002, you have to put every one of them on the same side. You can pick which side.

![An even split allows 830 small and 830 large committees. Putting all 2,002 on one side adds 342.](article.svg)

## Why 1,438?

That number makes for a useful example. The question I wanted answered was how much the two minimums matter as the problem gets bigger.

On 15 people, the highest minimum you can meet on both sevens and eights is 3,003 each. You can get there by picking one person, listing every seven-person committee that includes that person and every eight-person committee that leaves that person out. None of the sevens can be inside any of the eights.

Lower both minimums and you make room for other sizes. In the example, we lowered each one by 1,565, from 3,003 to 1,438.

For larger odd numbers of people, the two middle sizes change, but you can keep asking the same question. Start at the highest minimum you can meet on both sizes. Lower each minimum by the same percentage. How much do you give up by insisting on an even split of the other committees?

The dividing line in the paper is **one sixth of that starting minimum**.

There’s a qualification worth spelling out. The paper measures the gain against a yardstick that grows with the problem. For 15 people, you’d divide the starting minimum by seven, the smaller of the two middle sizes. For 17 people, you’d divide the new starting minimum by eight. And so on.

If you cut the minimums by one sixth or less, the advantage of dropping the even split shrinks to zero **relative to that yardstick** as the number of people grows. Cut them by a fixed fraction greater than one sixth, short of removing them altogether, and the relative advantage stays positive.

That doesn’t tell you when you’ll get your first extra committee on a particular list. It answers a different question: when does the cost of insisting on an even split stay large enough to matter on that scale?

## How the work was done

I directed the project. I didn’t develop the mathematical arguments or write the proofs. I used GPT-6.3 Astra through Hermes Agent to develop the arguments, prepare the manuscripts, write the programs that check the calculations and draft this article. Separate instances of the same model checked parts of the reasoning for errors.

The papers build on earlier work on antichains and on the number of smaller sets contained in a collection of larger ones. The references are in the papers. The programs check specific cases, including the example above. They don’t prove the result about what happens as the number of people grows. Neither paper has been peer reviewed.

[Read the main paper (PDF)](https://github.com/adambculler/middle-quotas/releases/download/v1.0.0/middle-quotas.pdf)

[Read the companion paper on tight minimums (PDF)](https://github.com/adambculler/middle-quotas/releases/download/v1.0.0/thresholds.pdf)

[Get the source files and run the checks on GitHub](https://github.com/adambculler/middle-quotas)
# Engine ask: what a spell costs now, and why (for Duet)

From Play PR 37 (engine 0.3.89). Wanted by the user: pointing at a card in hand shows how its price changed, for example "{14}{G}, 5 less from Dragons you control, 1 less from Dragonlord's Servant = {8}{G}". Today the price is stated only in the payment requests and the refusal text, and never with its source. `Costs` is internal; `AvailableAction` and `CardView` carry no total.

1. In the seat's view, for every card it may cast now (hand, command zone, castable exile), also while it can't pay: the total to cast now (601.2f), before targets.
2. With it, each adjustment: source object id and definition id, amount (generic and coloured), and kind (reduction, increase, commander tax 903.8).
3. On a creature type or word request: whose creatures the choice affects (Play guesses from the card's text).

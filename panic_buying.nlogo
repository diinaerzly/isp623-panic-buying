; =====================================================================
; Agent-Based Simulation of Panic Buying Cascades and
; Purchase-Limit Governance in a Supermarket Using NetLogo
; ISP623 Autonomous Agents - Group Project
;
; MAIN FILE - Owner: Member 1 (only Member 1 edits this file)
; Other members write code ONLY in their own .nls file.
; =====================================================================

__includes [ "shoppers.nls" "gossip.nls" "policy.nls" "metrics.nls" ]

breed [ shoppers shopper ]

globals [
  total-sold        ; total items bought by all shoppers
  stockout-ticks    ; number of ticks where at least one shelf was empty
]

patches-own [
  shelf?            ; true if this patch is a shelf
  stock             ; items left on this shelf
]

shoppers-own [
  shopper-type      ; "calm", "panic-prone" or "hoarder"
  fear              ; 0 to 1, how panicked the shopper is
  basket            ; items bought so far
]

to setup
  clear-all
  setup-store       ; shoppers.nls  (Member 1)
  setup-shoppers    ; shoppers.nls  (Member 1)
  setup-metrics     ; metrics.nls   (Member 3)
  reset-ticks
end

to go
  if ticks >= max-ticks [ stop ]
  ask shoppers [
    update-fear     ; gossip.nls    (Member 2)
    move-shopper    ; shoppers.nls  (Member 1)
    buy-items       ; shoppers.nls  (Member 1)
  ]
  restock-shelves   ; shoppers.nls  (Member 1)
  apply-policy      ; policy.nls    (Member 4)
  update-metrics    ; metrics.nls   (Member 3)
  tick
end
@#$#@#$#@
GRAPHICS-WINDOW
210
10
647
448
-1
-1
13.0
1
10
1
1
1
0
1
1
1
-16
16
-16
16
1
1
1
ticks
30.0

BUTTON
10
10
95
43
setup
setup
NIL
1
T
OBSERVER
NIL
NIL
NIL
NIL
1

BUTTON
105
10
190
43
go
go
T
1
T
OBSERVER
NIL
NIL
NIL
NIL
0

SLIDER
10
55
190
88
num-shoppers
num-shoppers
10
300
100.0
10
1
NIL
HORIZONTAL

SLIDER
10
95
190
128
initial-stock
initial-stock
5
100
20.0
5
1
NIL
HORIZONTAL

SLIDER
10
135
190
168
gossip-radius
gossip-radius
1
10
3.0
1
1
NIL
HORIZONTAL

SLIDER
10
175
190
208
limit-per-customer
limit-per-customer
1
10
2.0
1
1
NIL
HORIZONTAL

SLIDER
10
215
190
248
max-ticks
max-ticks
100
2000
500.0
100
1
NIL
HORIZONTAL

SWITCH
10
255
190
288
purchase-limit?
purchase-limit?
1
1
-1000

MONITOR
10
300
100
345
Stock left
total-stock
0
1
11

MONITOR
105
300
190
345
Items sold
total-sold
0
1
11

PLOT
660
10
960
210
Total Stock on Shelves
ticks
items
0.0
10.0
0.0
10.0
true
false
"" ""
PENS
"stock" 1.0 0 -13345367 true "" "plot total-stock"

@#$#@#$#@
## WHAT IS IT?

Agent-based simulation of panic buying cascades in a supermarket, and evaluation of a purchase-limit policy.

## HOW IT WORKS

Shoppers move around the store, sense empty shelves and panicking neighbours, update their fear, and decide how much to buy. Fear spreads between shoppers (gossip), which can trigger a stock-out cascade.

## HOW TO USE IT

1. Set the sliders.
2. Click setup, then go.
3. Turn on purchase-limit? to test the policy.

## FILES

- panic_buying.nlogo - main file and interface (Member 1)
- shoppers.nls - store layout, shopper movement and buying (Member 1)
- gossip.nls - fear and gossip sensing loop (Member 2)
- metrics.nls - reporters, plots and BehaviorSpace outputs (Member 3)
- policy.nls - purchase-limit and restock-announcement governance (Member 4)
@#$#@#$#@
default
true
0
Polygon -7500403 true true 150 5 40 250 150 205 260 250

circle
false
0
Circle -7500403 true true 0 0 300

person
false
0
Circle -7500403 true true 110 5 80
Polygon -7500403 true true 105 90 120 195 90 285 105 300 135 300 150 225 165 300 195 300 210 285 180 195 195 90
Rectangle -7500403 true true 127 79 172 94
Polygon -7500403 true true 195 90 240 150 225 180 165 105
Polygon -7500403 true true 105 90 60 150 75 180 135 105
@#$#@#$#@
NetLogo 6.4.0
@#$#@#$#@
setup
repeat 75 [ go ]
@#$#@#$#@
@#$#@#$#@
@#$#@#$#@
@#$#@#$#@
default
0.0
-0.2 0 0.0 1.0
0.0 1 1.0 0.0
0.2 0 0.0 1.0
link direction
true
0
Line -7500403 true 150 150 90 180
Line -7500403 true 150 150 210 180
@#$#@#$#@
0
@#$#@#$#@

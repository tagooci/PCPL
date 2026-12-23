let pair (x, y) = x + y, x - y
let curriedPair x y = x + y, x - y

let rec sumRange first last =
    if first > last then 0
    else first + sumRange (first + 1) last

let tailSum first last =
    let rec loop current total =
        if current > last then total
        else loop (current + 1) (total + current)
    loop first 0

let rec red ticks =
    if ticks = 0 then "Красный" else green (ticks - 1)
and green ticks =
    if ticks = 0 then "Зелёный" else yellow (ticks - 1)
and yellow ticks =
    if ticks = 0 then "Жёлтый" else red (ticks - 1)

let sumTuple (a: int, b: int, c: int, add) = add (a, b, c)
let sumCurried (a: int) (b: int) (c: int) add = add a b c

let triple a b c = a, b, c
let typedTriple a b c = a + 0, b + 0.0, c + ""

let addThree add a b c = add (add a b) c
let addInts = addThree (fun (x: int) y -> x + y)
let addFloats = addThree (fun (x: float) y -> x + y)
let addStrings = addThree (fun (x: string) y -> x + y)

let powers =
    [ for x in 1..10 do
        if x % 2 = 0 then yield x, x * x, x * x * x ]

let square x = x * x

let rec squaresIf (values: int list) =
    if values.IsEmpty then []
    else square values.Head :: squaresIf values.Tail

let rec squaresMatch = function
    | [] -> []
    | values -> square values.Head :: squaresMatch values.Tail

let even x = x % 2 = 0

let nested values =
    let numbers = List.sort (List.filter even values)
    let squares = List.map square numbers
    List.sum squares, List.fold (+) 0 squares, List.zip numbers squares

let pipeline values =
    let numbers = values |> List.filter even |> List.sort
    let squares = numbers |> List.map square
    let total = squares |> List.sum
    let folded = squares |> List.fold (+) 0
    let pairs = squares |> List.zip numbers
    total, folded, pairs

let composed values =
    let select = List.filter even >> List.sort
    let squares = select >> List.map square
    let total = squares >> List.sum
    let folded = squares >> List.fold (+) 0
    let pairs = squares >> List.zip (select values)
    total values, folded values, pairs values

let data = [4; 1; 6; 2; 3]
printfn "1. %A  %A" (pair (7, 3)) (curriedPair 7 3)
printfn "2. %d" (sumRange 1 10)
printfn "3. %d" (tailSum 1 10)
printfn "4. %A" (List.map red [0..3])
let firstSum = sumTuple (1, 2, 3, fun (x, y, z) -> x + y + z)
let secondSum = sumCurried 1 2 3 (fun x y z -> x + y + z)
printfn "5. %d  %d" firstSum secondSum
printfn "6. %A  %A" (triple true 1 'a') (typedTriple 1 2.5 "F#")
printfn "7. %d  %.1f  %s" (addInts 1 2 3) (addFloats 1.5 2.0 3.0)
    (addStrings "а" "б" "в")
printfn "8. %A" powers
printfn "9. %A  %A" (squaresIf data) (squaresMatch data)
printfn "10. %A" (nested data)
printfn "11. %A" (pipeline data)
printfn "12. %A" (composed data)

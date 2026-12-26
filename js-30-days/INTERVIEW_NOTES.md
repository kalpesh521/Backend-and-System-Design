# 30 Days of JavaScript: Interview Notes

Use this file to learn each question. Use [CHEATSHEET.md](CHEATSHEET.md) for a last quick look.

Each question has:

- **Hook**: the one line to memorise
- **Code**: the version to write in an interview
- **Points**: what to say while you explain it
- **Asked next**: the likely follow-up, with its answer

`n` is the input size in every complexity.

## All 30 in one table

Cover the right column and try to say each hook.

| # | Question | Hook |
|---|---|---|
| 1 | Hello World | Return a function that ignores its arguments |
| 2 | Counter | `return () => n++` |
| 3 | To Be Or Not To Be | Return an object of two functions; throw on failure |
| 4 | Counter II | Keep `init` untouched, change a copy |
| 5 | Map | Loop, push `fn(arr[i], i)` |
| 6 | Filter | Loop, push the **item** if `fn` is truthy |
| 7 | Reduce | `acc = fn(acc, x)`, start from `init` |
| 8 | Compose | `reduceRight`, starting from `x` |
| 9 | Arguments Length | `(...args) => args.length` |
| 10 | Once | A `called` flag in a closure |
| 11 | Memoize | `JSON.stringify(args)` as the key, check with `has` |
| 12 | Add Two Promises | `await Promise.all`, then add |
| 13 | Sleep | `new Promise(r => setTimeout(r, ms))` |
| 14 | Timeout Cancel | Return `() => clearTimeout(id)` |
| 15 | Interval Cancel | Call once now, then `setInterval` |
| 16 | Time Limit | `Promise.race` against a timer that rejects |
| 17 | Cache With Time Limit | `Map` of `{ value, id }`; clear the old timer |
| 18 | Debounce | Clear the timer, then set it again |
| 19 | Promise.all by hand | `res[i] = val`, count, resolve at the end |
| 20 | Is Object Empty | `Object.keys(obj).length === 0` |
| 21 | Chunk Array | `i += size`, `slice(i, i + size)` |
| 22 | Array Last | Prototype + normal `function` for `this` |
| 23 | Group By | `(res[key] ??= []).push(item)` |
| 24 | Sort By | Copy, then `fn(a) - fn(b)` |
| 25 | Join By ID | Index by id, merge with spread, sort |
| 26 | Flatten | Recurse with `depth - 1` |
| 27 | Compact Object | Drop falsy values, recurse into the rest |
| 28 | Event Emitter | `Map` of name → list; return `unsubscribe` |
| 29 | Array Wrapper | `valueOf` for `+`, `toString` for `String()` |
| 30 | Calculator | `return this` from every step |

---

# Part 1: Closures

**Definition to say aloud:** "A closure is a function together with the variables from the place where it was created. It can still use them after the outer function has returned."

**Where closures are used:** private data, counters, `once`, `memoize`, `debounce`, event handlers, React hooks.

## 1. Create Hello World Function

**Hook:** return a function that ignores its arguments.

```js
function createHelloWorld() {
  return function (...args) {
    return "Hello World";
  };
}
```

**Points**

- Functions are first-class: you can store them, pass them and return them.
- A function that takes or returns a function is a **higher-order function**.
- `createHelloWorld()` gives a function. `createHelloWorld()()` gives the string.

**Asked next: which function forms are hoisted?**

- A declaration (`function f() {}`) is fully hoisted, so you can call it before its line.
- `var f = function () {}` hoists only the name as `undefined`, so an early call throws a TypeError.
- `const f = ...` is in the temporal dead zone, so early use throws a ReferenceError.

**From my code:** in [1_HelloWorld.js](1_HelloWorld.js), `sum = a + b` has no `let` or `const`. That creates a global variable, and throws in strict mode. Write `const sum = a + b`.

## 2. Counter

**Hook:** `return () => n++`

```js
function createCounter(n) {
  return function () {
    return n++;
  };
}
```

**Points**

- `n++` returns the old value, then adds 1. `++n` adds 1, then returns the new value.
- The first call must return `n` itself, so `n++` is the right one.
- Each `createCounter()` call makes its own separate `n`.

**Asked next: what is the classic loop bug?** With `var`, all the callbacks share one variable. With `let`, each loop turn gets its own. See [output question 2](#output-questions).

## 3. To Be Or Not To Be

**Hook:** return an object of two functions; throw on failure.

```js
function expect(val) {
  return {
    toBe(other) {
      if (val !== other) throw new Error("Not Equal");
      return true;
    },
    notToBe(other) {
      if (val === other) throw new Error("Equal");
      return true;
    },
  };
}
```

**Points**

- Both methods share the same `val` through the closure.
- Throw `new Error("...")`, not a plain string, so you get a stack trace.
- This is how Jest's `expect(x).toBe(y)` is shaped. Jest itself uses `Object.is`.

**Asked next: `==`, `===` or `Object.is`?**

| Compare | `==` | `===` | `Object.is` |
|---|---|---|---|
| `1` and `"1"` | true | false | false |
| `null` and `undefined` | true | false | false |
| `NaN` and `NaN` | false | false | **true** |
| `0` and `-0` | true | true | **false** |

## 4. Counter II

**Hook:** keep `init` untouched, change a copy.

```js
function createCounterII(init) {
  let current = init;
  return {
    increment: () => ++current,
    decrement: () => --current,
    reset: () => (current = init),
  };
}
```

**Points**

- Use `++current` here, because each method returns the **new** value. This is the opposite of question 2.
- `current` is private: outside code can only change it through the three methods. This is the **module pattern**.

**Asked next: closure or class?** A class with a `#current` private field also works. Class methods are shared on the prototype, while a closure creates new functions for each object.

---

# Part 2: Array transforms

**Shared points for 5, 6 and 7**

- All take a callback, and none of them change the original array.
- All are O(n) time.
- You can't `break` out of the built-in ones. Use `for...of`, `some`, `every` or `find` to stop early.

## 5. Apply Transform Over Each Element (map)

**Hook:** loop, push `fn(arr[i], i)`.

```js
function map(arr, fn) {
  const res = [];
  for (let i = 0; i < arr.length; i++) {
    res.push(fn(arr[i], i));
  }
  return res;
}
```

**Points**

- The result always has the same length as the input.
- Pass the index as the second argument. Forgetting it is the common mistake.

**Asked next: why does `["1","2","3"].map(parseInt)` give `[1, NaN, NaN]`?** `map` passes `(item, index)`, and `parseInt` reads the index as the number base. Use `.map(Number)`.

**Asked next: `map` or `forEach`?** `map` returns a new array. `forEach` returns `undefined` and is only for side effects.

## 6. Filter Elements from Array

**Hook:** push the **item** if `fn` is truthy.

```js
function filter(arr, fn) {
  const res = [];
  for (let i = 0; i < arr.length; i++) {
    if (fn(arr[i], i)) res.push(arr[i]);
  }
  return res;
}
```

**Points**

- Push `arr[i]`, not the result of `fn`.
- Truthy is enough. Don't write `=== true`.
- `arr.filter(Boolean)` removes every falsy value.

**Falsy values:** `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined`, `NaN`. Everything else is truthy, including `[]`, `{}` and `"0"`.

## 7. Array Reduce Transformation

**Hook:** `acc = fn(acc, x)`, start from `init`.

```js
function reduce(nums, fn, init) {
  let acc = init;
  for (const x of nums) {
    acc = fn(acc, x);
  }
  return acc;
}
```

**Points**

- An empty array returns `init`.
- The accumulator can be any type: number, object, array, Map or promise.
- With the built-in, forgetting to `return` the accumulator makes it `undefined` on the next turn.

**Asked next: what if there is no initial value?** The built-in uses the first item and starts from the second. On an empty array it throws a TypeError.

---

# Part 3: Function transforms

**Shared idea:** take a function, return a new function with extra behaviour. This is a **decorator** or wrapper.

**`...` has two jobs**

- In parameters it is **rest**: `(...args)` collects arguments into an array.
- In a call or a literal it is **spread**: `fn(...args)` opens the array out.

**What is `this`?**

| How it is called | `this` is |
|---|---|
| `obj.fn()` | `obj` |
| `fn()` | `undefined` in strict mode, otherwise the global object |
| `new Fn()` | The new object |
| `fn.call(ctx)`, `apply`, `bind` | `ctx` |
| Arrow function | Taken from the surrounding code; can't be changed |

## 8. Function Composition

**Hook:** `reduceRight`, starting from `x`.

```js
function compose(functions) {
  return function (x) {
    return functions.reduceRight((acc, fn) => fn(acc), x);
  };
}
```

**Points**

- It runs right to left: `compose([f, g, h])(x)` is `f(g(h(x)))`.
- An empty list returns `x`, because `x` is the initial value.

**Asked next: compose or pipe?** `pipe` runs left to right, so use `reduce` in place of `reduceRight`.

**Asked next: write `curry`.** Currying turns `f(a, b, c)` into `f(a)(b)(c)`.

```js
function curry(fn) {
  return function curried(...args) {
    if (args.length >= fn.length) return fn.apply(this, args);
    return (...more) => curried.apply(this, [...args, ...more]);
  };
}
```

## 9. Return Length of Arguments Passed

**Hook:** `(...args) => args.length`

```js
function argumentsLength(...args) {
  return args.length;
}
```

**Points**

- `args` is a real array, so `map` and `filter` work on it.
- `null` and `undefined` still count if they are passed.

**Asked next: `arguments` or `...args`?** `arguments` is array-like (no `map`) and doesn't exist in arrow functions. Prefer rest parameters.

**Asked next: what is `fn.length`?** The number of declared parameters before the first default or rest parameter.

## 10. Allow One Function Call

**Hook:** a `called` flag in a closure.

```js
function once(fn) {
  let called = false;
  return function (...args) {
    if (called) return undefined;
    called = true;
    return fn.apply(this, args);
  };
}
```

**Points**

- This question wants `undefined` on later calls. Lodash's `once` returns the first result again. Say which one you are building.
- Set `called = true` **before** calling `fn`, so a call from inside `fn` can't run it twice.
- Real uses: one-time setup, payment button, single database connection.

**Asked next: `call`, `apply` or `bind`?** `call` takes arguments one by one. `apply` takes an array. `bind` doesn't run now; it returns a new function.

## 11. Memoize

**Hook:** `JSON.stringify(args)` as the key, check with `has`.

```js
function memoize(fn) {
  const cache = new Map();
  return function (...args) {
    const key = JSON.stringify(args);
    if (cache.has(key)) return cache.get(key);
    const result = fn.apply(this, args);
    cache.set(key, result);
    return result;
  };
}
```

**Points**

- It trades memory for speed. A repeat call skips `fn` but still pays to build the key.
- Only memoize **pure** functions: same input gives the same output, with no side effects.
- `if (cache.get(key))` is wrong: a cached `0`, `""` or `false` looks like a miss.
- `(2, 3)` and `(3, 2)` are different keys.

**From my code:** [11_cache_memoize](11_cache_memoize) uses `{}` with `n in cache`. That is correct here because every key starts with `[`. With raw string keys, `"toString" in {}` is `true`, so `Map` is the safer habit.

**Asked next: what are the limits of a `JSON.stringify` key?**

- Functions, `undefined`, `NaN` and `null` all become `null` inside an array, so they clash.
- Circular objects and `BigInt` throw.
- `{a:1,b:2}` and `{b:2,a:1}` give different keys.

**Asked next: how do you stop the cache growing forever?** Set a maximum size with LRU eviction, or add an expiry time. For one object argument, use a `WeakMap`.

---

# Part 4: Promises and time

**Definition to say aloud:** "A promise is an object for a value that will arrive later. It is pending, then either fulfilled or rejected, and it settles only once."

**Event loop order**

1. Synchronous code
2. All microtasks: `.then`, `.catch`, `.finally`, code after `await`, `queueMicrotask`
3. One macrotask: `setTimeout`, `setInterval`, I/O; then back to step 2

**The four combinators**

| Method | Fulfils when | Rejects when |
|---|---|---|
| `Promise.all` | All fulfil | Any one rejects |
| `Promise.allSettled` | All settle | Never |
| `Promise.race` | First to settle fulfilled | First to settle rejected |
| `Promise.any` | First one fulfils | All reject (`AggregateError`) |

**async/await rules**

- An `async` function always returns a promise.
- `await` pauses only that function, not the whole program.
- The function passed to `new Promise` runs **immediately** and synchronously.
- `fetch` rejects only when the request itself fails, not for a 404 or 500. Check `res.ok`.

## 12. Add Two Promises

**Hook:** `await Promise.all`, then add.

```js
async function addTwoPromises(promise1, promise2) {
  const [a, b] = await Promise.all([promise1, promise2]);
  return a + b;
}
```

**Points**

- The result order matches the input order, not the finish order.
- `Promise.all` handles a rejection from either promise straight away.

**Asked next: is `await p1; await p2` slower?** Not here, because both promises have already started. It is slower when you **start** the work one at a time: `await getA(); await getB();`.

**From my code:** in [12_Promise.js](12_Promise.js), `getFile()` has no error handling. Wrap the `await` in `try/catch`, or add `.catch()` to the call.

## 13. Sleep

**Hook:** `new Promise(r => setTimeout(r, ms))`

```js
function sleep(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}
```

**Points**

- It doesn't block: other code runs while it waits.
- `ms` is the **minimum** delay. Busy synchronous code makes it longer.
- Pass `resolve`, not `resolve()`. With the brackets it runs at once.

**Asked next: write a retry with a delay.** This is a common use of `sleep`.

```js
async function retry(fn, times, delay) {
  for (let i = 1; i <= times; i++) {
    try {
      return await fn(); // await is needed, or catch won't see the rejection
    } catch (err) {
      if (i === times) throw err;
      await sleep(delay);
    }
  }
}
```

## 14. Timeout Cancellation

**Hook:** return `() => clearTimeout(id)`.

```js
function cancellable(fn, args, t) {
  const id = setTimeout(() => fn(...args), t);
  return () => clearTimeout(id);
}
```

**Points**

- `setTimeout` returns an id (an object in Node), and `clearTimeout` needs it.
- Clearing a timer that has already fired does nothing and is safe.
- `setTimeout(fn(...args), t)` is wrong, because it runs `fn` immediately.

**Asked next: where is this used?** React `useEffect` cleanup: `return () => clearTimeout(id)`.

## 15. Interval Cancellation

**Hook:** call once now, then `setInterval`.

```js
function cancellableInterval(fn, args, t) {
  fn(...args);
  const id = setInterval(() => fn(...args), t);
  return () => clearInterval(id);
}
```

**Points**

- `setInterval` waits `t` before its first call, so the question needs one call by hand first.
- An interval that is never cleared keeps running and holds its variables in memory.

**Asked next: what if the work takes longer than the interval?** Async calls can overlap. Use a `setTimeout` that schedules the next one after the work finishes.

## 16. Promise Time Limit

**Hook:** `Promise.race` against a timer that rejects.

```js
function timeLimit(fn, t) {
  return async function (...args) {
    let id;
    const timeout = new Promise((_, reject) => {
      id = setTimeout(() => reject("Time Limit Exceeded"), t);
    });
    try {
      return await Promise.race([fn.apply(this, args), timeout]);
    } finally {
      clearTimeout(id);
    }
  };
}
```

**Points**

- The first promise to settle wins, whether it fulfils or rejects.
- `finally` clears the timer so it isn't left running.
- LeetCode wants the string. In real code, reject with `new Error(...)`.

**Asked next: does the slow function stop?** No. `race` only ignores its result. To really cancel a `fetch`, use `AbortController` and pass its `signal`.

## 17. Cache With Time Limit

**Hook:** `Map` of `{ value, id }`; clear the old timer.

```js
class TimeLimitedCache {
  constructor() {
    this.cache = new Map();
  }
  set(key, value, duration) {
    const old = this.cache.get(key);
    if (old) clearTimeout(old.id);
    const id = setTimeout(() => this.cache.delete(key), duration);
    this.cache.set(key, { value, id });
    return Boolean(old);
  }
  get(key) {
    return this.cache.has(key) ? this.cache.get(key).value : -1;
  }
  count() {
    return this.cache.size;
  }
}
```

**Points**

- `set` returns `true` only if a live key was already there.
- If you don't clear the old timer, it deletes the **new** value too early. This is the main trap.
- The arrow function in `setTimeout` keeps `this` pointing at the cache.

**Asked next: can you do it without timers?** Store `expiresAt = Date.now() + duration` and check it in `get`. That avoids many timers, but `count` must skip expired keys. Redis combines both ideas: it checks on read and also cleans up in the background.

**Asked next: `Map` or object?**

| | `Map` | Object |
|---|---|---|
| Key types | Any | String or symbol |
| Size | `.size` | `Object.keys(o).length` |
| Order | Insertion order | Integer-like keys first, then insertion order |
| Inherited keys | None | Has a prototype |
| JSON | Not directly | Yes |

## 18. Debounce

**Hook:** clear the timer, then set it again.

```js
function debounce(fn, t) {
  let id;
  return function (...args) {
    clearTimeout(id);
    id = setTimeout(() => fn.apply(this, args), t);
  };
}
```

**Points**

- `id` must be **outside** the returned function, so every call shares it.
- Only the last call runs, with the last arguments.
- Outer normal function + inner arrow keeps the caller's `this`.
- In React, don't create the debounced function again on every render. Keep it in `useMemo` or `useRef`.

**Asked next: debounce or throttle?** Debounce waits for a pause: search box, autosave. Throttle runs at most once per interval: scroll, mouse move.

```js
function throttle(fn, t) {
  let last = -Infinity;
  return function (...args) {
    const now = Date.now();
    if (now - last < t) return;
    last = now;
    return fn.apply(this, args);
  };
}
```

## 19. Execute Asynchronous Functions in Parallel (Promise.all)

**Hook:** `res[i] = val`, count, resolve at the end.

```js
function promiseAll(functions) {
  return new Promise((resolve, reject) => {
    if (functions.length === 0) return resolve([]);
    const res = new Array(functions.length);
    let done = 0;
    functions.forEach((fn, i) => {
      fn()
        .then((val) => {
          res[i] = val;
          done++;
          if (done === functions.length) resolve(res);
        })
        .catch(reject);
    });
  });
}
```

**Points**

- `res.push(val)` is wrong, because it gives finish order.
- `res.length === n` is wrong too: setting the last index first makes the length full early. Use a counter.
- Without the empty check, an empty list never resolves.
- Only the first `reject` counts. The other functions keep running.
- This question passes **functions**. The real `Promise.all` takes promises or plain values, so wrap each one in `Promise.resolve(p)`.

**Asked next: are they truly parallel?** No. JavaScript runs on one thread. The **waiting** overlaps, so call it concurrent. Real parallel work needs Worker threads.

**Asked next: run at most `limit` at a time.**

```js
async function runWithLimit(functions, limit) {
  const res = new Array(functions.length);
  let next = 0;
  async function worker() {
    while (next < functions.length) {
      const i = next++;
      res[i] = await functions[i]();
    }
  }
  await Promise.all(Array.from({ length: limit }, worker));
  return res;
}
```

---

# Part 5: JSON and arrays

| Direction | Method |
|---|---|
| JSON string → JS value | `JSON.parse(str)`; throws SyntaxError on bad input |
| JS value → JSON string | `JSON.stringify(value)` |

**What `JSON.stringify` changes**

| Value | In an object | In an array |
|---|---|---|
| `undefined`, function, symbol | Key dropped | `null` |
| `NaN`, `Infinity` | `null` | `null` |
| `Date` | ISO string | ISO string |
| `Map`, `Set` | `{}` | `{}` |
| `BigInt`, circular reference | Throws | Throws |

**Shallow or deep copy?** `{ ...obj }`, `[...arr]` and `Object.assign` copy one level, so nested objects are still shared. For a deep copy use `structuredClone(obj)`. It handles `Date`, `Map` and circular references, but throws on functions.

## 20. Is Object Empty

**Hook:** `Object.keys(obj).length === 0`

```js
function isEmpty(obj) {
  return Object.keys(obj).length === 0;
}
```

**Points**

- It works for arrays too, because indexes are keys.
- `obj === {}` is always false: objects compare by reference.
- It is O(n), because it builds the full key list.

**Asked next: can it be faster?** Yes. Return `false` at the first key.

```js
function isEmptyFast(obj) {
  for (const key in obj) {
    if (Object.hasOwn(obj, key)) return false;
  }
  return true;
}
```

`for...in` also visits inherited keys, so `Object.hasOwn` filters them out.

## 21. Chunk Array

**Hook:** `i += size`, `slice(i, i + size)`

```js
function chunk(arr, size) {
  const res = [];
  for (let i = 0; i < arr.length; i += size) {
    res.push(arr.slice(i, i + size));
  }
  return res;
}
```

**Points**

- `slice` is safe past the end, so the short last chunk needs no special case.
- O(n) time and space.
- Real uses: batch API calls, bulk database inserts, pagination.

**Asked next: `slice` or `splice`?** `slice(start, end)` copies and leaves the array alone. `splice(start, count)` removes items from the original.

## 22. Array Prototype Last

**Hook:** prototype + normal `function` for `this`.

```js
Array.prototype.last = function () {
  return this.length === 0 ? -1 : this[this.length - 1];
};
```

**Points**

- `this` is the array the method is called on.
- An arrow function fails, because it has no `this` of its own.
- Check `length`, not the value. The last item could be `0` or `null`.
- In real code, don't add to built-in prototypes: it can clash with libraries or future JavaScript. Use `arr.at(-1)`.

**Asked next: what is the prototype chain?** When a property isn't on the object, JavaScript looks on its prototype, then the next one, until `null`. For an array: `arr` → `Array.prototype` → `Object.prototype` → `null`.

## 23. Group By

**Hook:** `(res[key] ??= []).push(item)`

```js
Array.prototype.groupBy = function (fn) {
  const res = {};
  for (const item of this) {
    const key = fn(item);
    (res[key] ??= []).push(item);
  }
  return res;
};
```

**Points**

- `??=` assigns only if the left side is `null` or `undefined`.
- O(n) time.
- Object keys become strings: `1` and `"1"` land in the same group.
- With `{}`, a key such as `"constructor"` finds an inherited value and breaks. `Object.create(null)` or a `Map` avoids that.

**Asked next: is there a built-in?** Yes, in newer engines: `Object.groupBy(arr, fn)` (ES2024, Node 21+).

**Asked next: `??` or `||`?** `??` falls back only for `null` and `undefined`. `||` falls back for every falsy value, so `0 || 5` is `5` but `0 ?? 5` is `0`.

## 24. Sort By

**Hook:** copy, then `fn(a) - fn(b)`.

```js
function sortBy(arr, fn) {
  return [...arr].sort((a, b) => fn(a) - fn(b));
}
```

**Points**

- `sort` changes the original array, so copy it first.
- The compare function returns negative (a first), positive (b first) or 0 (keep order).
- With no compare function it sorts as **strings**: `[10, 9, 1]` becomes `[1, 10, 9]`.
- O(n log n) time. It has been stable since ES2019: equal items keep their order.

**Asked next: how do you sort strings, or in descending order?** Strings: `a.localeCompare(b)`. Descending: `fn(b) - fn(a)`. ES2023 also has `arr.toSorted()`, which doesn't change the original.

## 25. Join Two Arrays by ID

**Hook:** index by id, merge with spread, sort.

```js
function join(arr1, arr2) {
  const byId = new Map();
  for (const item of arr1) byId.set(item.id, item);
  for (const item of arr2) {
    byId.set(item.id, { ...byId.get(item.id), ...item });
  }
  return [...byId.values()].sort((a, b) => a.id - b.id);
}
```

**Points**

- In a spread, the later one wins, so `arr2` goes second.
- Spreading `undefined` is safe and adds nothing, so new ids need no check.
- Let `n` be both arrays together. Indexing is O(n), and the sort makes it O(n log n). Nested loops would be O(n²).

**Asked next: which SQL join is this?** A `FULL OUTER JOIN` on `id`, where the second table's values win.

## 26. Flatten Deeply Nested Array

**Hook:** recurse with `depth - 1`.

```js
function flat(arr, n) {
  const res = [];
  function walk(list, depth) {
    for (const item of list) {
      if (Array.isArray(item) && depth > 0) walk(item, depth - 1);
      else res.push(item);
    }
  }
  walk(arr, n);
  return res;
}
```

**Points**

- When `n` is 0, nothing is flattened.
- Use `Array.isArray`. `typeof []` is `"object"`.
- One shared `res` avoids copying the results again at every level.
- The built-in is `arr.flat(depth)`. The default depth is 1, and `flat(Infinity)` flattens everything.

**Asked next: do it without recursion.** Use a stack. This version flattens every level.

```js
function flatAll(arr) {
  const stack = [...arr];
  const res = [];
  while (stack.length) {
    const item = stack.pop();
    if (Array.isArray(item)) stack.push(...item);
    else res.push(item);
  }
  return res.reverse();
}
```

## 27. Compact Object

**Hook:** drop falsy values, recurse into the rest.

```js
function compactObject(obj) {
  if (obj === null || typeof obj !== "object") return obj;
  if (Array.isArray(obj)) return obj.filter(Boolean).map(compactObject);
  const res = {};
  for (const [key, value] of Object.entries(obj)) {
    if (value) res[key] = compactObject(value);
  }
  return res;
}
```

**Points**

- Check `null` first: `typeof null` is `"object"`.
- Empty `[]` and `{}` stay, because they are truthy.
- For arrays, filter first, then recurse.
- O(n) time over all the nested values.

**Asked next: write a deep clone.** It has the same recursive shape.

```js
function deepClone(value, seen = new WeakMap()) {
  if (value === null || typeof value !== "object") return value;
  if (value instanceof Date) return new Date(value);
  if (seen.has(value)) return seen.get(value); // circular reference
  const copy = Array.isArray(value) ? [] : {};
  seen.set(value, copy);
  for (const key of Object.keys(value)) {
    copy[key] = deepClone(value[key], seen);
  }
  return copy;
}
```

---

# Part 6: Classes

**Points for every class question**

- A class is mostly cleaner syntax over constructor functions and prototypes.
- Methods live on the prototype and are shared. Fields belong to each object.
- `#name` is a private field.
- In a child class, call `super()` before using `this`.
- Class declarations are not usable before their line.

**What does `new` do?**

1. Creates an empty object.
2. Links it to `Fn.prototype`.
3. Runs `Fn` with `this` set to that object.
4. Returns the object, unless `Fn` returns another object itself.

## 28. Event Emitter

**Hook:** `Map` of name → list; return `unsubscribe`.

```js
class EventEmitter {
  constructor() {
    this.events = new Map();
  }
  subscribe(name, callback) {
    if (!this.events.has(name)) this.events.set(name, []);
    const entry = { callback };
    this.events.get(name).push(entry);
    return {
      unsubscribe: () => {
        const left = this.events.get(name).filter((e) => e !== entry);
        this.events.set(name, left);
      },
    };
  }
  emit(name, args = []) {
    const list = this.events.get(name) ?? [];
    return list.map((e) => e.callback(...args));
  }
}
```

**Points**

- `emit` returns the results in subscription order, or `[]` if nobody is listening.
- The `{ callback }` wrapper gives each subscription its own identity. If the same function is added twice, only the right one is removed.
- `filter` makes a new list, so unsubscribing **during** an emit doesn't skip anyone.
- `unsubscribe` is an arrow function, so `this` is still the emitter.

**Asked next: which design pattern is this?** Observer, often called publish/subscribe. You see it in Node's `EventEmitter`, DOM events and Redux `subscribe`.

**Asked next: what goes wrong if nobody unsubscribes?** A memory leak: the emitter keeps every callback, and everything it closes over, alive.

## 29. Array Wrapper

**Hook:** `valueOf` for `+`, `toString` for `String()`.

```js
class ArrayWrapper {
  constructor(nums) {
    this.nums = nums;
  }
  valueOf() {
    return this.nums.reduce((sum, x) => sum + x, 0);
  }
  toString() {
    return `[${this.nums.join(",")}]`;
  }
}
```

**Points**

- `obj1 + obj2` tries `valueOf` first. `String(obj)` and `` `${obj}` `` try `toString` first.
- Give `reduce` the initial `0`, or an empty array throws.
- `JSON.stringify(this.nums)` also gives the right string.

**Asked next: explain these results.**

| Expression | Result | Why |
|---|---|---|
| `[] + []` | `""` | Both become empty strings |
| `[] + {}` | `"[object Object]"` | Empty string + object as a string |
| `1 + "2"` | `"12"` | `+` with a string joins |
| `"3" - 1` | `2` | `-` always converts to numbers |

`Symbol.toPrimitive` overrides both methods when it is present.

## 30. Calculator with Method Chaining

**Hook:** `return this` from every step.

```js
class Calculator {
  constructor(value) {
    this.result = value;
  }
  add(x) {
    this.result += x;
    return this;
  }
  subtract(x) {
    this.result -= x;
    return this;
  }
  multiply(x) {
    this.result *= x;
    return this;
  }
  divide(x) {
    if (x === 0) throw new Error("Division by zero is not allowed");
    this.result /= x;
    return this;
  }
  power(x) {
    this.result **= x;
    return this;
  }
  getResult() {
    return this.result;
  }
}
```

**Points**

- `getResult` returns the number, so it ends the chain.
- Check for zero yourself. In JavaScript `5 / 0` is `Infinity`, not an error.
- It runs in call order, not in maths order: `add(2).multiply(3)` adds first.
- This style is a **fluent interface**. jQuery and query builders use it.

**Asked next: why is `0.1 + 0.2 !== 0.3`?** Numbers are stored in binary floating point, so the result is slightly off. Compare with `Math.abs(a - b) < Number.EPSILON`, and store money as whole paise or cents.

---

# Output questions

Say the answer before opening it.

**1. Event loop**

```js
console.log("A");
setTimeout(() => console.log("B"), 0);
Promise.resolve().then(() => console.log("C"));
console.log("D");
```

<details><summary>Answer</summary>

`A D C B`

Synchronous code first, then the microtask, then the timer.
</details>

**2. `var` in a loop**

```js
for (var i = 0; i < 3; i++) setTimeout(() => console.log(i), 0);
```

<details><summary>Answer</summary>

`3 3 3`

All three callbacks share one `i`. With `let` it prints `0 1 2`.
</details>

**3. async/await order**

```js
async function run() {
  console.log(1);
  await null;
  console.log(2);
}
run();
console.log(3);
```

<details><summary>Answer</summary>

`1 3 2`

An async function runs synchronously until its first `await`.
</details>

**4. Promise body**

```js
new Promise((resolve) => {
  console.log(1);
  resolve();
  console.log(2);
}).then(() => console.log(3));
console.log(4);
```

<details><summary>Answer</summary>

`1 2 4 3`

The promise body is synchronous, and `resolve()` doesn't stop it.
</details>

**5. Lost `this`**

```js
const user = {
  name: "Asha",
  normal() { return this?.name; },
  arrow: () => typeof this?.name,
};
const lost = user.normal;
console.log(user.normal());
console.log(lost());
console.log(user.arrow());
```

<details><summary>Answer</summary>

`Asha undefined undefined`

`lost()` has no object before the dot. The arrow function ignores `user` and uses the outer `this`. (In a browser, `window.name` is a string, so results there can differ.)
</details>

**6. Shallow copy**

```js
const a = { x: 1, inner: { y: 1 } };
const b = { ...a };
b.x = 2;
b.inner.y = 2;
console.log(a.x, a.inner.y);
```

<details><summary>Answer</summary>

`1 2`

Spread copies one level, so `inner` is still shared.
</details>

---

# How to revise

1. **First pass:** read one part a day. Write each function on paper from its hook.
2. **Second pass:** use only the table at the top. Open a question only when you get stuck.
3. **Day before:** read the traps and output questions, then [CHEATSHEET.md](CHEATSHEET.md).

**Asked most often, so know these without notes:** debounce and throttle, memoize, `Promise.all`, flatten, deep clone, event emitter, curry, and the event loop output order.

**In the interview**

1. Repeat the question and ask about edge cases: empty input, falsy values, `this`.
2. Write the simple version first.
3. Test it aloud with one example.
4. State the time and space complexity, then mention the built-in version.

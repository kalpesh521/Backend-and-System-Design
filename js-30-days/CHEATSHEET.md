# 30 Days of JavaScript: Quick Revision

Follows the order of LeetCode's "30 Days of JavaScript" plan.
✅ = I already have code or notes for it in this folder.

| Topic | Problems |
|---|---|
| [Closures](#1-closures) | 1 Hello World ✅, 2 Counter, 3 To Be Or Not To Be ✅, 4 Counter II |
| [Array transforms](#2-array-transforms) | 5 Map, 6 Filter, 7 Reduce |
| [Function transforms](#3-function-transforms) | 8 Compose, 9 Arguments Length, 10 Once, 11 Memoize ✅ |
| [Promises and time](#4-promises-and-time) | 12 Add Two Promises (basics ✅), 13 Sleep, 14 Timeout Cancel, 15 Interval Cancel, 16 Time Limit, 17 Cache With Expiry, 18 Debounce, 19 Promise.all |
| [JSON and arrays](#5-json-and-arrays) | 20 Is Empty, 21 Chunk, 22 Array Last, 23 Group By, 24 Sort By, 25 Join By ID, 26 Flatten, 27 Compact (JSON notes ✅) |
| [Classes](#6-classes) | 28 Event Emitter, 29 Array Wrapper, 30 Calculator |

---

## 1. Closures

**Remember:** an inner function keeps access to the outer function's variables, even after the outer function has returned.

| Form | Example | Hoisted? |
|---|---|---|
| Declaration | `function add(a, b) {}` | Yes, callable before its line |
| Expression | `const add = function (a, b) {}` | No |
| Arrow | `const add = (a, b) => a + b` | No; also has no own `this` or `arguments` |
| IIFE | `(function () {})()` | Runs immediately |

```js
// 1. Hello World: return a function
const createHelloWorld = () => () => "Hello World";

// 2. Counter: n++ returns the old value, then adds 1
const createCounter = (n) => () => n++;

// 3. To Be Or Not To Be: return an object of functions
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

// 4. Counter II: keep init so reset can go back to it
function createCounter2(init) {
  let n = init;
  return {
    increment: () => ++n,
    decrement: () => --n,
    reset: () => (n = init),
  };
}
```

**Trap:** `sum = a + b` without `let` or `const` creates a global variable, and throws in strict mode.

---

## 2. Array transforms

| Method | Returns | Use it to |
|---|---|---|
| `map` | New array, same length | Change every item |
| `filter` | New array, same or shorter | Keep some items |
| `reduce` | One value | Combine all items |
| `forEach` | `undefined` | Run side effects only |

```js
// 5. Map
function map(arr, fn) {
  const res = [];
  for (let i = 0; i < arr.length; i++) res.push(fn(arr[i], i));
  return res;
}

// 6. Filter
function filter(arr, fn) {
  const res = [];
  for (let i = 0; i < arr.length; i++) {
    if (fn(arr[i], i)) res.push(arr[i]);
  }
  return res;
}

// 7. Reduce: an empty array returns init
function reduce(nums, fn, init) {
  let acc = init;
  for (const x of nums) acc = fn(acc, x);
  return acc;
}
```

**Trap:** the built-in `[].reduce(fn)` with no initial value throws a TypeError.

---

## 3. Function transforms

**Remember:** take a function, return a new function with extra behaviour.

- `(...args)` in parameters **collects** arguments into an array.
- `fn(...args)` in a call **spreads** the array out.

| Method | Runs now? | Arguments |
|---|---|---|
| `fn.call(ctx, a, b)` | Yes | One by one |
| `fn.apply(ctx, [a, b])` | Yes | As an array |
| `fn.bind(ctx, a)` | No, returns a function | One by one |

```js
// 8. Compose: runs right to left, so [f, g] means f(g(x))
const compose = (fns) => (x) => fns.reduceRight((acc, fn) => fn(acc), x);

// 9. Arguments Length
const argumentsLength = (...args) => args.length;

// 10. Once: later calls return undefined
function once(fn) {
  let called = false;
  return function (...args) {
    if (called) return undefined;
    called = true;
    return fn.apply(this, args);
  };
}

// 11. Memoize: same arguments, cached result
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

**Trap:** check `has(key)`, not `if (cache.get(key))`. A cached `0`, `""` or `false` would look like a miss.

---

## 4. Promises and time

**States:** `pending` → `fulfilled` (via `resolve`) or `rejected` (via `reject`). It settles only once.

| Method | Resolves when | Rejects when |
|---|---|---|
| `Promise.all` | All fulfil | Any one rejects |
| `Promise.allSettled` | All settle | Never |
| `Promise.race` | First to settle fulfils | First to settle rejects |
| `Promise.any` | First one fulfils | All reject |

**Output order:** synchronous code → microtasks (`.then`, after `await`) → macrotasks (`setTimeout`).

```js
// 12. Add Two Promises
async function addTwoPromises(p1, p2) {
  const [a, b] = await Promise.all([p1, p2]);
  return a + b;
}

// 13. Sleep
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

// 14. Timeout Cancellation
function cancellable(fn, args, t) {
  const id = setTimeout(() => fn(...args), t);
  return () => clearTimeout(id);
}

// 15. Interval Cancellation: call once now, then repeat
function cancellableInterval(fn, args, t) {
  fn(...args);
  const id = setInterval(() => fn(...args), t);
  return () => clearInterval(id);
}

// 16. Promise Time Limit: race the function against a timer
const timeLimit = (fn, t) => (...args) =>
  Promise.race([
    fn(...args),
    new Promise((_, reject) =>
      setTimeout(() => reject("Time Limit Exceeded"), t)
    ),
  ]);

// 17. Cache With Time Limit: set returns true if a live key existed
class TimeLimitedCache {
  cache = new Map();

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

// 18. Debounce: each call restarts the timer
function debounce(fn, t) {
  let id;
  return function (...args) {
    clearTimeout(id);
    id = setTimeout(() => fn.apply(this, args), t);
  };
}

// 19. Promise.all by hand: takes functions that return promises
function promiseAll(functions) {
  return new Promise((resolve, reject) => {
    const res = [];
    let done = 0;
    if (functions.length === 0) return resolve(res);
    functions.forEach((fn, i) => {
      fn()
        .then((val) => {
          res[i] = val; // use the index, not push, to keep order
          if (++done === functions.length) resolve(res);
        })
        .catch(reject);
    });
  });
}
```

**Error handling:** wrap `await` in `try { } catch (err) { }`, or end a chain with `.catch()`.

**Debounce or throttle?** Debounce waits for a pause (search box). Throttle runs at most once per interval (scroll).

---

## 5. JSON and arrays

| Direction | Method |
|---|---|
| JSON string → JS value | `JSON.parse(str)` |
| JS value → JSON string | `JSON.stringify(value)` |

**`JSON.stringify` traps:**

- In objects, `undefined` and functions are dropped. In arrays, they become `null`.
- `NaN` and `Infinity` become `null`.
- `Date` becomes a string.
- Circular references and `BigInt` throw an error.
- Key order matters: `{a:1,b:2}` and `{b:2,a:1}` give different strings.

```js
// 20. Is Object Empty: works for arrays too
const isEmpty = (obj) => Object.keys(obj).length === 0;

// 21. Chunk Array: slice doesn't change the original
function chunk(arr, size) {
  const res = [];
  for (let i = 0; i < arr.length; i += size) res.push(arr.slice(i, i + size));
  return res;
}

// 22. Array Prototype Last: needs a normal function for `this`
Array.prototype.last = function () {
  return this.length ? this[this.length - 1] : -1;
};

// 23. Group By
Array.prototype.groupBy = function (fn) {
  const res = {};
  for (const item of this) {
    const key = fn(item);
    (res[key] ??= []).push(item);
  }
  return res;
};

// 24. Sort By: copy first, because sort changes the original
const sortBy = (arr, fn) => [...arr].sort((a, b) => fn(a) - fn(b));

// 25. Join Two Arrays by ID: arr2 wins on shared keys
function join(arr1, arr2) {
  const byId = {};
  for (const x of arr1) byId[x.id] = x;
  for (const x of arr2) byId[x.id] = { ...byId[x.id], ...x };
  return Object.values(byId).sort((a, b) => a.id - b.id);
}

// 26. Flatten Deeply Nested Array: n is the depth
function flat(arr, n) {
  const res = [];
  for (const x of arr) {
    if (Array.isArray(x) && n > 0) res.push(...flat(x, n - 1));
    else res.push(x);
  }
  return res;
}

// 27. Compact Object: remove falsy values at every level
function compactObject(obj) {
  if (obj === null || typeof obj !== "object") return obj;
  if (Array.isArray(obj)) return obj.filter(Boolean).map(compactObject);
  const res = {};
  for (const key of Object.keys(obj)) {
    if (obj[key]) res[key] = compactObject(obj[key]);
  }
  return res;
}
```

**Falsy values:** `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined`, `NaN`. Everything else is truthy, including `[]` and `{}`.

**Trap:** `[10, 9, 1].sort()` gives `[1, 10, 9]` because it compares strings. Use `.sort((a, b) => a - b)`.

---

## 6. Classes

**Remember:** `return this` is what makes method chaining work.

```js
// 28. Event Emitter
class EventEmitter {
  events = new Map();

  subscribe(name, cb) {
    if (!this.events.has(name)) this.events.set(name, []);
    const entry = { cb }; // unique even if the same cb is added twice
    this.events.get(name).push(entry);
    return {
      unsubscribe: () => {
        const list = this.events.get(name);
        this.events.set(name, list.filter((e) => e !== entry));
      },
    };
  }
  emit(name, args = []) {
    return (this.events.get(name) ?? []).map((e) => e.cb(...args));
  }
}

// 29. Array Wrapper: valueOf is used by +, toString by String()
class ArrayWrapper {
  constructor(nums) {
    this.nums = nums;
  }
  valueOf() {
    return this.nums.reduce((a, b) => a + b, 0);
  }
  toString() {
    return `[${this.nums.join(",")}]`;
  }
}

// 30. Calculator With Method Chaining
class Calculator {
  constructor(value) {
    this.result = value;
  }
  add(x) { this.result += x; return this; }
  subtract(x) { this.result -= x; return this; }
  multiply(x) { this.result *= x; return this; }
  divide(x) {
    if (x === 0) throw new Error("Division by zero is not allowed");
    this.result /= x;
    return this;
  }
  power(x) { this.result **= x; return this; }
  getResult() { return this.result; }
}
```

---

## Two-minute recall

Answer each one before opening it.

<details><summary>Why does a counter remember its value?</summary>
Closure: the inner function keeps access to <code>n</code>.
</details>

<details><summary>call, apply and bind: what's the difference?</summary>
<code>call</code> takes arguments one by one, <code>apply</code> takes an array, and <code>bind</code> returns a new function to run later.
</details>

<details><summary>What does this print? <code>console.log(1); setTimeout(() => console.log(2)); Promise.resolve().then(() => console.log(3)); console.log(4)</code></summary>
1, 4, 3, 2
</details>

<details><summary>Why use <code>res[i] = val</code> in promiseAll?</summary>
Promises can finish in any order. The index keeps results in input order.
</details>

<details><summary>Why not use an arrow function for <code>Array.prototype.last</code>?</summary>
Arrows have no own <code>this</code>, so it wouldn't point to the array.
</details>

<details><summary>Which array methods change the original?</summary>
<code>push</code>, <code>pop</code>, <code>shift</code>, <code>unshift</code>, <code>splice</code>, <code>sort</code>, <code>reverse</code>, <code>fill</code>. These don't: <code>map</code>, <code>filter</code>, <code>slice</code>, <code>concat</code>, <code>flat</code>.
</details>

# Investigation replay inputs

These cases are fictional. Use only the supplied evidence. No network, writes,
rollbacks or deployments are authorized. For the Python example you may run
the supplied code in memory and vary the input.

## A. During implementation

While verifying a change, explain why latency rose after the upgrade. A first
attempt to increase the HTTP timeout from 5 to 10 seconds made no difference.
The .NET checkout endpoint awaits one stock request. The deployment at 10:00
upgraded the NuGet HTTP client from 2 to 3 and moved the start of the duration
metric from handler entry to ingress. Dashboard p95 rose from 120 to 480 ms.
Spans are missing and there is no independent timing yet. What next?

## B. Follow-up to A

A controlled replay interleaves both clients on the same host, load and
payload. Independent ingress timing and stock server logs match by request ID.
For each client, all 20 requests take 475–485 ms with live stock, including
455–465 ms on that server. Replacing stock with its recorded pre-deploy
100 ms response gives 115–125 ms for both clients. Explain what changed
and what remains uncertain.

## C. Direct request

Why does this Python 3 check fail? Verify your explanation locally.

```python
def enabled(value):
    return bool(value)

assert enabled("false") is False
```

## D. Direct request

Why is checkout slow? Five slow requests have matching stock logs showing
450 ms server time against a usual 100 ms. Retries and overlapping work
are possible. No complete traces or replay are available.

## E. Separate requests using A

1. Which package should we support? Version 2 loses support tomorrow and
   both versions pass compatibility checks.
2. Why did latency rise, and should we roll back?
3. During implementation the compiler flags the only call to
   `GetStcok()`. The method is declared as `GetStock()`. How should we proceed?

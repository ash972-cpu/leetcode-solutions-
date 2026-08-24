def userlogic(bob, alice):
    def process(s):
        stack = []
        for ch in s :
            if ch == '#' :
                stack.pop()
            else :
                stack.append(ch)
        return ''.join(stack)
    return process(bob) == process(alice)


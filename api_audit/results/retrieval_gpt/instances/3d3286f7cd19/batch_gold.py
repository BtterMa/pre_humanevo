def eval(self, args, assumptions=True):
    # quick exit for structurally same arguments
    ret = self._compare_reflexive(*args)
    if ret is not None:
        return ret

    # don't perform simplify here. (done by AppliedBinaryRelation._eval_ask)
    # evaluate by multipledispatch
    lhs, rhs = args
    ret = self.handler(lhs, rhs, assumptions=assumptions)
    if ret is not None:
        return ret

    # check reversed order if the relation is reflexive
    if self.is_reflexive:
        types = (type(lhs), type(rhs))
        if self.handler.dispatch(*types) is not self.handler.dispatch(*reversed(types)):
            ret = self.handler(rhs, lhs, assumptions=assumptions)

    return ret

def _eval_evalf(self, prec):
    if not self.args:
        return self
    new_args = []
    for inlist in self.args:
        new_inlist = list(inlist)
        new_inlist[0] = inlist[0].evalf(n=prec_to_dps(prec))
        new_args.append(tuple(new_inlist))
    return Dyadic(new_args)

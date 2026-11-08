from concurrent.futures import ThreadPoolExecutor, as_completed
from alliance_controls import source,run_case,b

def main():
    cases=[]
    ident,code=source(135)
    cases.append((ident,{'matrix_sparse_api':code.replace('expr.todok()','{(i,j):v for i,j,v in expr.row_list()}')}))
    ident,code=source(139)
    cases.append((ident,{'division_nonrecursive_api':code.replace('return A / lamda','return A.mul(1 / lamda)')}))
    ident,code=source(146)
    lu=code.replace('    return a.LUsolve(b)', '''    m,n = a.shape
    _,o = b.shape
    L,U,swaps = a.lu()
    x = a.zeros((n,o),a.domain)
    ddm_ilu_solve(x,L,U,swaps,b)
    return x''')
    start=lu.index('    if a.cols');end=lu.index('    m,n =',start)
    check=lu[:start]+"    a._check(a, 'lu_solve', b, a.rows, b.rows)\n"+lu[end:]
    cases.append((ident,{'ddm_lu_api':lu,'ddm_lu_and_check':check}))
    ident,code=source(150)
    cases.append((ident,{'nilradical_function_receiver':code.replace('H.nilradical_mod_p(p)','nilradical_mod_p(H, p, q=q)')}))
    ident,code=source(151)
    scale=code.replace('    if not gens:', '    d = gens[0].denom if len(gens)==1 else (ilcm(*[g.denom for g in gens]) if gens else 1)\n    if not gens:').replace('self.represent(g) for g in gens','self.represent(d * g) for g in gens')
    denom=scale.replace('return Submodule(self, W)','return Submodule(self, W, denom=d)')
    empty=denom.replace('    if not gens:\n        W =', "    if not gens:\n        raise ValueError('Need at least one generator.')\n        W =")
    cases.append((ident,{'integral_representations_only':scale,'integral_and_denominator':denom,'submodule_empty_guard':empty}))
    ident,code=source(152)
    scalar=code.replace('dm[i, i]','dm[i, i].element').replace('dm[i, j]','dm[i, j].element')
    criterion=scalar.replace('if K.is_negative(a) or not K.is_zero(a % d):','if not 0 <= a < d:')
    domain=criterion.replace('    m, n = dm.shape', '    if not dm.domain.is_ZZ:\n        return False\n    m, n = dm.shape',1)
    cases.append((ident,{'domain_scalar_elements':scalar,'hnf_remainder_condition':criterion,'hnf_integer_domain':domain}))
    ident,code=source(153)
    code=code.replace('    return PrimeIdeal(I, p, ZK)', '''    m,n = I.matrix.shape
    f = m-n
    G = ZK.matrix * I.matrix
    gens = [ZK.parent(G[:,j], denom=ZK.denom) for j in range(G.shape[1])]
    alpha = _two_elt_rep(gens,ZK,p,f=f)
    return PrimeIdeal(ZK,p,alpha,f)''')
    cases.append((ident,{'prime_ideal_constructor':code}))
    ident,code=source(154)
    cases.append((ident,{'round_two_return_protocol':code.replace('ZK = round_two(T, radicals={p: radical}).ZK','ZK, dK = round_two(T, radicals={p: radical})')}))
    ident,code=source(157)
    imports=code.replace('    from sympy.polys.numberfields.utilities import isolate\n','').replace('    from sympy.polys.numberfields.subfield import field_isomorphism_factor\n','').replace('    from sympy.polys.polyerrors import NotImplementedError as _SympyNotImplementedError\n','')
    receiver=imports.replace('n = a.degree()','n = a.minpoly.degree()')
    cases.append((ident,{'isomorphism_imports_removed':imports,'isomorphism_degree_receiver':receiver}))
    ident,code=source(163)
    cases.append((ident,{'body_inertia_precondition':code.replace('getattr(body, "frame", None) is None','not body.is_rigidbody')}))
    ident,code=source(164)
    delta=code.replace('    return ', '    delta = QQ.from_sympy(_sympify(delta))\n    return ',1)
    output=delta.replace('    return self.to_DM().lll_transform(delta=delta).to_Matrix()', '''    basis, transform = self.to_DM().lll_transform(delta=delta)
    return basis.to_Matrix(), transform.to_Matrix()''')
    cases.append((ident,{'lll_delta_type':delta,'lll_tuple_result':output}))
    ident,code=source(165)
    cases.append((ident,{'implicit_region_expression':code.replace('self.as_expr()','self.equation')}))
    ident,code=source(168)
    imported=code.replace('    if order != 1:', '    from sympy.solvers.ode.ode import dsolve\n    if order != 1:',1)
    equation=imported.replace('dsolve(s, func,','dsolve(Eq(func.diff(x), s), func,')
    cases.append((ident,{'lie_solver_import':imported,'lie_solver_equation_argument':equation}))
    ident,code=source(169)
    names=code.replace('match = self.r','match = self.r3')
    imported=names.replace('    eq =','    from sympy.solvers.ode.ode import dsolve\n    eq =',1)
    cases.append((ident,{'lie_match_attribute':names,'lie_public_solver_reentry':imported}))
    ident,code=source(173)
    lists=code.replace('return optimum, x, y','return optimum, list(x), list(y)')
    start=lists.index('    for i in range(m):')
    helper=lists[:start]+'''    tab = Matrix([[A,B],[-C,D]])
    r_original = ['x_%s'%j for j in range(n)]
    s_original = ['y_%s'%j for j in range(m)]
    tab,r,s = _simplex(tab,r_original.copy(),s_original.copy())
    x = [tab[s.index(v),-1] if v in s else S.Zero for v in r_original]
    y = [tab[-1,r.index(v)] if v in r else S.Zero for v in s_original]
    return tab[-1,-1],x,y
'''
    cases.append((ident,{'simplex_output_lists_only':lists,'simplex_internal_api':helper}))
    ident,code=source(179)
    coords=code.replace('self.real','self.x').replace('self.imag','self.y').replace('other.real','other.x').replace('other.imag','other.y')
    start=coords.index('    if not isinstance(other,');end=coords.index('    if other.x',start)
    coercion=coords[:start]+'''    x,y = self._get_xy(other)
    if x is None:
        return NotImplemented
    other = self.__class__(x,y)
'''+coords[end:]
    cases.append((ident,{'gaussian_member_names':coords,'gaussian_operand_api':coercion}))
    ident,code=source(180)
    cases.append((ident,{'power_module_format_api':code.replace('return "%s(%s)" % (sqrt, self._print(expr.base))','return "%s(%s)" % (self._module_format(sqrt), self._print(expr.base))')}))
    ident,code=source(183)
    cases.append((ident,{'dispatcher_register_receiver':code.replace('self.register(', 'self._dispatcher.add(')}))
    ident,code=source(184)
    code=code.replace('f = ecm_one_factor(m, B1=B1, B2=B2, max_curve=max_curve, seed=seed)', 'random.seed(seed)\n        f = ecm_one_factor(m, B1=B1, B2=B2, max_curve=max_curve)')
    cases.append((ident,{'ecm_factor_arguments':code}))
    ident,code=source(188)
    kind=code.replace('rot_type = self._rot_type','rot_type = self._rot_type.title()')
    angles=kind.replace('amounts = self._amounts','amounts = self.coordinates if self._amounts is None else self._amounts')
    frames=angles.replace('parent = self._parent.frame','parent = self.parent_interframe').replace('child = self._child.frame','child = self.child_interframe')
    cases.append((ident,{'joint_rotation_type_only':kind,'joint_rotation_angles':angles,'joint_interframes':frames}))
    ident,code=source(189)
    position=code.replace('    rel_pos =', '    child_point.set_pos(parent_point, self.planar_coordinates[0]*self.planar_vectors[0]+self.planar_coordinates[1]*self.planar_vectors[1])\n    rel_pos =',1)
    parent=position.replace('    rel_pos =','    parent_point.set_vel(parent_interframe, 0)\n    rel_pos =',1)
    child=parent.replace('    rel_pos =','    child_point.set_vel(child_interframe, 0)\n    rel_pos =',1)
    cases.append((ident,{'joint_position_precondition':position,'joint_parent_velocity':parent,'joint_child_velocity':child}))
    ident,code=source(197)
    start=code.index('    expr =');end=code.index('    return self.from_sympy',start)
    flat=code[:start]+'''    data, metadata = self.to_sympy().to_flat_nz()
    domain, elements = construct_domain(data, **opts)
'''+code[end:]
    rebuild=flat.replace('self.from_sympy(elements, domain)','self.from_flat_nz(elements, metadata, domain)')
    cases.append((ident,{'construct_domain_flat_arguments':flat,'construct_domain_and_rebuild':rebuild}))
    ident,code=source(200)
    cases.append((ident,{'evalf_precision_conversion':code.replace('coeff.evalf(prec)','coeff.evalf(prec_to_dps(prec))')}))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for future in as_completed([pool.submit(run_case,*case) for case in cases]):future.result()

if __name__=='__main__':main()

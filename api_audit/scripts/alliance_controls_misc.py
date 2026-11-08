from concurrent.futures import ThreadPoolExecutor, as_completed
from alliance_controls import source,run_case,b

def main():
    cases=[]
    ident,code=source(2)
    receiver=code.replace('self.nonflat','self._nonflat_cls_')
    imported=receiver.replace('    nonflat =','    from inspect import signature\n    nonflat =',1)
    cases.append((ident,{'nonflat_receiver_only':receiver,'nonflat_and_signature_import':imported}))
    ident,code=source(108)
    namespace=code.replace('cos_zenith = cosd(', 'cos_zenith = tools.cosd(')
    helper=namespace.replace('        dni = (ghi - dhi) / cos_zenith\n        if dni_clear is not None:\n            dni = dni.where(dni <= dni_clear, dni_clear)', '        dni = pvlib.irradiance.dni(ghi, dhi, solar_zenith, clearsky_dni=dni_clear, clearsky_tolerance=1.1)')
    cases.append((ident,{'irradiance_cosine_name_only':namespace,'irradiance_dni_api':helper}))
    ident,code=source(111)
    output=code.replace("self.albedo = weather['albedo']", "self.results.albedo = weather['albedo']")
    helper=output.replace("weather['albedo']","_tuple_from_dfs(weather, 'albedo')")
    fallback=helper.replace("    self.results.albedo = _tuple_from_dfs(weather, 'albedo')", "    try:\n        self.results.albedo = _tuple_from_dfs(weather, 'albedo')\n    except KeyError:\n        self.results.albedo = tuple(a.albedo for a in self.system.arrays)")
    cases.append((ident,{'albedo_output_only':output,'albedo_table_api':helper,'albedo_default_fallback':fallback}))
    ident,code=source(112)
    cap=code.replace('    return dhi * am / dni_extra', '''    max_am = 1.0 / (np.cos(np.radians(90.0)) + 0.50572 * (96.07995 - 90.0) ** -1.6364)
    am = np.where(solar_zenith >= 90, max_am, am)
    return dhi * am / dni_extra''')
    cases.append((ident,{'airmass_boundary_only':cap}))
    ident,code=source(113)
    params=code.replace('    params.update(kwargs)',"    params['format'] = 'json'\n    params['api_key'] = api_key\n    params.update(kwargs)")
    output=params.replace("    return _get_solcast('historic/radiation_and_weather', params, api_key,\n                        map_variables)","    data = _get_solcast('historic/radiation_and_weather', params, api_key, map_variables)\n    return data, {'latitude': latitude, 'longitude': longitude}")
    cases.append((ident,{'solcast_query_only':params,'solcast_query_and_metadata':output}))
    ident,code=source(117)
    frame=code.replace('    if isinstance(ghi, pd.Series):',"    if isinstance(datetime_or_doy, pd.DatetimeIndex):\n        return pd.DataFrame(OrderedDict(dni=dni,dhi=dhi,kt=kt),index=datetime_or_doy)\n    if isinstance(ghi, pd.Series):")
    start=frame.index('    kt = ghi_h /');end=frame.index('\n    dhi =',start)
    helper=frame[:start]+'''    kt = clearness_index(ghi, zenith, dni_extra, min_cos_zenith=min_cos_zenith, max_clearness_index=1)
'''+frame[end:]
    cases.append((ident,{'orgill_output_frame':frame,'orgill_clearness_api':helper}))
    ident,code=source(119)
    names=code.replace('self.local_names','set()')
    scope=names.replace('self._should_repr_global_name(target_id)','_should_repr_global_name(target_id)')
    cases.append((ident,{'assertion_locals_placeholder':names,'assertion_global_helper_receiver':scope}))
    ident,code=source(120)
    start=code.index('        warnings.warn(');end=code.index('        return msg',start)
    warning=code[:start]+'''        warnings.warn(KEYWORD_MSG_ARG.format(func=func_name), stacklevel=3)
'''+code[end:]
    def fix_usage(text):
        start=text.index('            from _pytest.outcomes import fail');end=text.index('        from _pytest.warning_types',start)
        return text[:start]+'''            from pytest import UsageError
            raise UsageError(f'Passing both ``reason`` and ``msg`` to pytest.{func_name}(...) is not permitted.')
'''+text[end:]
    cases.append((ident,{'warning_format_api':warning,'usage_error_api':fix_usage(code),'warning_and_usage_apis':fix_usage(warning)}))
    ident,code=source(123)
    cases.append((ident,{'exception_stringify_api':code.replace('self._check_match(exc, match)','re.search(match, self._stringify_exception(exc))')}))
    ident,code=source(125)
    fitted=code.replace('self._fit(vals)','self._fit(data, orient)')
    covariance=fitted.replace('self._fit(data, orient).scotts_factor() * vals.std(ddof=1)','np.sqrt(self._fit(data, orient).covariance.squeeze())')
    final=covariance.replace('    if orient == "xy":', '    if self.gridsize is None:\n        return data[orient].to_numpy()\n    if orient == "xy":',1)
    cases.append((ident,{'kde_fit_arguments':fitted,'kde_fit_covariance':covariance,'kde_and_no_grid':final}))
    ident,code=source(130)
    first=code.replace('rec = self._get_free_indices_rec(expr)','rec = None')
    leaf=first.replace('self._get_tensor_element(expr, indices)','_get_array_element_or_slice(expr, indices)')
    cases.append((ident,{'array_free_indices_placeholder':first,'array_leaf_api':leaf}))
    with ThreadPoolExecutor(max_workers=3) as pool:
        for future in as_completed([pool.submit(run_case,*case) for case in cases]):future.result()

if __name__=='__main__':main()

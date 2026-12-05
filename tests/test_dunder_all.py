def test_explicit_reexports ()->None :
    from validator import __all__ as root_all 
    from validator .deprecated .tools import __all__ as tools 
    from validator .main import __all__ as main 
    from validator .networks import __all__ as networks 
    from validator .types import __all__ as types 

    for name ,export_all in [('main',main ),('networks',networks ),('deprecated.tools',tools ),('types',types )]:
        for export in export_all :
            assert export in root_all ,f'{export } is in `validator.{name }.__all__` but missing in `validator.__all__`'


def test_explicit_reexports_exist ()->None :
    import validator 

    for name in validator .__all__ :
        assert hasattr (validator ,name ),f'{name } is in `validator.__all__` but `from validator import {name }` fails'

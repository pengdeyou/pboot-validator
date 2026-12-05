def test_explicit_reexports ()->None :
    from pboot_web.validator import __all__ as root_all 
    from pboot_web.validator .deprecated .tools import __all__ as tools 
    from pboot_web.validator .main import __all__ as main 
    from pboot_web.validator .networks import __all__ as networks 
    from pboot_web.validator .types import __all__ as types 

    for name ,export_all in [('main',main ),('networks',networks ),('deprecated.tools',tools ),('types',types )]:
        for export in export_all :
            assert export in root_all ,f'{export } is in `validator.{name }.__all__` but missing in `validator.__all__`'


def test_explicit_reexports_exist ()->None :
    import pboot_web.validator as validator

    for name in validator .__all__ :
        assert hasattr (validator ,name ),f'{name } is in `validator.__all__` but `from validator import {name }` fails'

def test_explicit_reexports ()->None :
    from pboot_validator import __all__ as root_all 
    from pboot_validator .deprecated .tools import __all__ as tools 
    from pboot_validator .main import __all__ as main 
    from pboot_validator .networks import __all__ as networks 
    from pboot_validator .types import __all__ as types 

    for name ,export_all in [('main',main ),('networks',networks ),('deprecated.tools',tools ),('types',types )]:
        for export in export_all :
            assert export in root_all ,f'{export } is in `pboot_validator.{name }.__all__` but missing in `pboot_validator.__all__`'


def test_explicit_reexports_exist ()->None :
    import pboot_validator 

    for name in pboot_validator .__all__ :
        assert hasattr (pboot_validator ,name ),f'{name } is in `pboot_validator.__all__` but `from pboot_validator import {name }` fails'

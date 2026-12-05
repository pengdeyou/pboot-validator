from unittest .mock import patch 

import pytest 
from packaging .version import parse as parse_version 

import pboot_web.validator as validator
from pboot_web.validator .version import check_pydantic_core_version ,version_info ,version_short 


def test_version_info ():
    version_info_fields =[
    'pydantic version',
    'pydantic-core version',
    'pydantic-core build',
    'python version',
    'platform',
    'related packages',
    'commit',
    ]

    s =version_info ()
    assert all (f'{field }:'in s for field in version_info_fields )
    assert s .count ('\n')==6 


def test_standard_version ():
    v =parse_version (validator .VERSION )
    assert str (v )==validator .VERSION 


def test_version_attribute_is_present ():
    assert hasattr (validator ,'__version__')


def test_version_attribute_is_a_string ():
    assert isinstance (validator .__version__ ,str )


def test_check_pydantic_core_version ()->None :
    assert check_pydantic_core_version ()


@pytest .mark .thread_unsafe (reason ='Monkeypatching')
@pytest .mark .parametrize ('version,expected',(('2.1','2.1'),('2.1.0','2.1')))
def test_version_short (version ,expected ):
    with patch ('pboot_web.validator.version.VERSION',version ):
        assert version_short ()==expected 

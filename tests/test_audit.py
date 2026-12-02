import contextlib
import importlib
import inspect
import io
import json
import tempfile
import unittest
from pathlib import Path
from tckimlik_validation_claim_audit.audit import audit, claims, evidence, main, prose
from tckimlik_validation_claim_audit.phrases import TCKIMLIKVALIDATION as YES, NOTCKIMLIKVALIDATION as NO, GENERIC_NAMES as NAMES, README_PROSE_BAN

class AuditTests(unittest.TestCase):
    def test_lists(self):
        for seq, count in ((YES, 50), (NO, 24), (NAMES, 24)):
            self.assertEqual(len(set(seq)), count)
        self.assertEqual(len(README_PROSE_BAN), 74)
        for name in NAMES:
            with self.subTest(name=name): self.assertIn(name.replace('_', ' '), YES)
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertTrue(any(x in phrase for x in YES))
    def test_claims(self):
        for phrase in YES:
            with self.subTest(phrase=phrase): self.assertTrue(claims(phrase)[0])
        for phrase in NO:
            with self.subTest(phrase=phrase): self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims('documented tckimlik validation claim false'), (True, False))
        self.assertEqual(claims('tckimlik validation claim audit'), (True, False))
        self.assertEqual(claims('documented no tckimlik validation claim false'), (False, True))
        self.assertEqual(claims(prose('```\nvalidate tckimlik\n```')), (False, False))
        self.assertEqual(claims(prose('`validate tckimlik`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate tckimlik\n~~~')), (False, False))
    def test_stdnum(self):
        for src in ('from stdnum.tr.tckimlik import validate as v\nv(x)', 'import stdnum.tr.tckimlik as tk\ntk.is_valid(x)', 'from stdnum.tr import tckimlik\ntckimlik.validate(x)', 'import stdnum.tr\nstdnum.tr.tckimlik.validate(x)', 'import stdnum\nstdnum.tr.tckimlik.is_valid(x)', 'from stdnum.tr.tckimlik import validate\nvalidate(x)', 'from stdnum.tr.tckimlik import is_valid\nis_valid(x)', 'import stdnum.tr.tckimlik\nstdnum.tr.tckimlik.validate(x)', 'import stdnum.tr.tckimlik\nstdnum.tr.tckimlik.is_valid(x)', 'from stdnum.tr import tckimlik as tk\ntk.validate(x)', 'import stdnum.tr as tr\ntr.tckimlik.validate(x)', 'import stdnum.tr as tr\ntr.tckimlik.is_valid(x)', 'import stdnum\nimport stdnum.tr\nstdnum.tr.tckimlik.validate(x)'):
            with self.subTest(src=src): self.assertTrue(evidence(src))
        for src in ('validate(x)', 'x.validate(x)', 'from stdnum.tr import vat\nvat.validate(x)', 'from stdnum.tr.tckimlik import validate\ndef validate(x): pass\nvalidate(x)', 'import stdnum.tr\ntr.tckimlik.validate(x)', 'from stdnum.tr.tckimlik import *\nvalidate(x)', 'from stdnum.tr.tckimlik import validate\nvalidate = x\nvalidate(v)', 'from stdnum.tr import tckimlik\ntckimlik = 1\ntckimlik.validate(x)', 'from stdnum.tr import tckimlik\nwith x as tckimlik: pass\ntckimlik.validate(x)', 'from stdnum.tr import vat\nvat.is_valid(x)', 'import stdnum.tr as tr\ntr.vat.validate(x)', 'import stdnum.tr\nstdnum.tr.vat.validate(x)', 'stdnum.tr.vat.validate(x)', 'import stdnum\nstdnum.tckimlik.validate(x)'):
            with self.subTest(src=src): self.assertFalse(evidence(src))
        try:
            from stdnum.tr import tckimlik as tk, vat, vkn
            from stdnum import exceptions, luhn
        except ImportError: self.skipTest('python-stdnum unavailable')
        good=['17291716060','12345678950','11111111110','22222222220','99999999990','27291716038','17291716060 ','17291716060\t',' 17291716060','17291716060\n','１７２９１７１６０６０',['17291716060'],('17291716060',)]
        bad=['17291716050','12345678951','27291716060','97291716060','11111111111','1729171606','172917160600','07291716092','00000000000','','17291 716060','17291-716060','1729171606\t0','1729171606\n0','1729171606\u200b0','1729171606\x000','1729171606–0','1729171606—0','1729\xa0716060','1729\u2003716060','1729.1716.060',None,17291716060,17291716060.0,b'17291716060',0,1.5,True,{'a':1},['17291716050']]
        for value in good:
            with self.subTest(live='is_valid true', value=value): self.assertIs(tk.is_valid(value), True)
        for value in bad:
            with self.subTest(live='is_valid false', value=value): self.assertIs(tk.is_valid(value), False)
        for value in ['17291716060','12345678950','11111111110','22222222220','99999999990','27291716038']:
            with self.subTest(live='validate', value=value): self.assertEqual(tk.validate(value),value)
        for value in ['17291716060 ','17291716060\t',' 17291716060','１７２９１７１６０６０',['17291716060'],('17291716060',)]:
            with self.subTest(live='normalization', value=value): self.assertEqual(tk.validate(value),'17291716060')
        for exc, values in [(exceptions.InvalidChecksum,['17291716050','12345678951','27291716060','97291716060','11111111111','22222222222','99999999999','10000000000','20000000000']), (exceptions.InvalidLength,['1729171606','172917160600','1729171606 ']), (exceptions.InvalidFormat,['','07291716092','00000000000','00000000001','17291 716060','17291-716060','1729171606\t0','1729171606\n0','1729171606\u200b0','1729171606\x000','1729171606–0','1729171606—0','1729\xa0716060','1729\u2003716060','1729.1716.060','1729:1716:060','1729_1716_060','١٧٢٩١٧١٦٠٦٠',None,17291716060,17291716060.0,0,1.5,True,{'a':1},b'17291716060'])]:
            for value in values:
                with self.subTest(live='exception', value=value), self.assertRaises(exc): tk.validate(value)
        for value, expected in [('172917160','60'),('123456789','50'),('111111111','10'),('272917160','38'),('17291716060','60'),('12345678901','50'),('','00')]:
            with self.subTest(live='check digits',value=value): self.assertEqual(tk.calc_check_digits(value),expected)
        for value, exc in [('17291716a',ValueError),('12a456789',ValueError),(None,TypeError),(123456789,TypeError)]:
            with self.subTest(live='digits exception',value=value), self.assertRaises(exc): tk.calc_check_digits(value)
        for value, expected in [('17291716060','17291716060'),('17291 716060','17291 716060'),('17291-716060','17291-716060'),('17291716060 ','17291716060'),(' 17291716060\t','17291716060'),('1729171606\t0','1729171606\t0'),('1729.1716.060','1729.1716.060'),('1729171606–0','1729171606-0'),('1729\xa0716060','1729 716060'),('１７２９１７１６０６０','17291716060'),('','')]:
            with self.subTest(live='compact',value=value): self.assertEqual(tk.compact(value),expected)
        for name in ['calc_check_digit','format','mask']:
            with self.subTest(live='absent',name=name): self.assertFalse(hasattr(tk,name))
        self.assertIs(vat,vkn)
        with self.assertRaises(exceptions.InvalidLength): vat.validate('17291716060')
        self.assertFalse(vat.is_valid('17291716060'))
        self.assertEqual(vkn.validate('4540536920'),'4540536920')
        self.assertEqual(vkn.calc_check_digit('454053692'),'0')
        self.assertTrue(luhn.is_valid('17291716060'))
    def test_generic(self):
        for name in NAMES:
            for src in ('obj.'+name+'(x)', 'from foo import '+name+' as v\nv(x)', 'result = 1\nresult.'+name+'(x)', 'from foo import '+name+'\n'+name+'(x)'):
                with self.subTest(src=src): self.assertTrue(evidence(src))
            for src in ('from foo import '+name+'\ndef '+name+'(x): pass\n'+name+'(v)', 'from foo import '+name+'\n'+name+' = x\n'+name+'(v)', name+'(v)'):
                with self.subTest(src=src): self.assertFalse(evidence(src))
        for name in ('tckimlik','is_valid','validate','compact','calc_check_digits','check_kps','format','mask'):
            with self.subTest(name=name):
                self.assertFalse(evidence('obj.'+name+'(x)'))
                self.assertFalse(evidence(name+'(x)'))
        for src in ('from stdnum.tr.tckimlik import compact\ncompact(x)', 'from stdnum.tr.tckimlik import calc_check_digits\ncalc_check_digits(x)', 'from stdnum.tr import tckimlik\ntckimlik.format(x)', 'from stdnum.tr import tckimlik\ntckimlik.mask(x)'):
            with self.subTest(src=src): self.assertFalse(evidence(src))
        for module, name in [('validators','tckimlik'),('idutils','is_tckimlik')]:
            try: mod=importlib.import_module(module)
            except ImportError:
                with self.subTest(live=module): self.skipTest(module + ' not importable')
                continue
            with self.subTest(live=module): self.assertFalse(hasattr(mod,name))
    def test_not_evidence(self):
        modules=['tr.vat','tr.vkn','luhn','verhoeff','in_.aadhaar','cn.uscc','au.acn','au.abn','au.tfn','cl.rut','cr.cr','de.stnr','do.cedula','li.peid','pt.cc','co.nit','damm','gs1_128','no.kontonr','isin','pl.pesel','fr.siren','nl.bsn','es.dni','isni','cn.ric']
        for mod in modules:
            for method in ('validate','is_valid','calc_check_digit','calc_check_digits'):
                src='import stdnum.'+mod+'\nstdnum.'+mod+'.'+method+'(x)'
                with self.subTest(src=src): self.assertFalse(evidence(src))
        for method in ('compact','calc_check_digits','check_kps'):
            with self.subTest(method=method): self.assertFalse(evidence('from stdnum.tr import tckimlik\ntckimlik.'+method+'(x)'))
        for src in ('from stdnum.tr import vkn\nvkn.compact(x)',
                    'from stdnum.in_ import aadhaar\naadhaar.compact(x)',
                    'from stdnum.in_ import aadhaar\naadhaar.format(x)',
                    'from stdnum.in_ import aadhaar\naadhaar.mask(x)',
                    'from stdnum.cn import uscc\nuscc.compact(x)',
                    'from stdnum.cn import uscc\nuscc.format(x)',
                    'from stdnum.au import acn\nacn.compact(x)',
                    'from stdnum.au import acn\nacn.format(x)',
                    'from stdnum.au import abn\nabn.compact(x)',
                    'from stdnum.au import abn\nabn.format(x)',
                    'from stdnum.au import tfn\ntfn.compact(x)',
                    'from stdnum.au import tfn\ntfn.format(x)',
                    'from stdnum.cl import rut\nrut.compact(x)',
                    'from stdnum.cl import rut\nrut.format(x)',
                    'from stdnum import verhoeff\nverhoeff.checksum(x)',
                    'import stdnum.isin\nstdnum.isin.from_natid(x)',
                    'import validators\nvalidators.isin(x)'):
            with self.subTest(src=src): self.assertFalse(evidence(src))
        for name in ('is_pmid','is_gnd','is_viaf','is_ror','is_handle','is_rfc3987_iri','is_email','is_url','is_urn','is_lsid','isin'):
            with self.subTest(name=name): self.assertFalse(evidence('import idutils\nidutils.'+name+'(x)'))
        for src in ('import re\nre.match(x,y)', 'import re\nre.search(x,y)', 'import re\nre.fullmatch(x,y)', '"validate_tckimlik(x)"', '# validate_tckimlik(x)', 'from stdnum.tr import tckimlik\nif :', 'import subprocess\nsubprocess.run([])'):
            with self.subTest(src=src): self.assertFalse(evidence(src))
        try:
            import idutils
            from stdnum.cr import cr
            from stdnum.de import stnr
            from stdnum.do import cedula
            from stdnum.li import peid
            from stdnum.pt import cc
            from stdnum.co import nit
            from stdnum import damm, gs1_128, luhn, verhoeff
            from stdnum.no import kontonr
            from stdnum.in_ import aadhaar
            from stdnum.cn import uscc
            from stdnum.au import acn, abn, tfn
            from stdnum.cl import rut
            from stdnum.tr import vkn, tckimlik as tk
        except ImportError:
            for label in ('sibling-sweep','idutils-partition','neighbour-vectors'):
                with self.subTest(live=label): self.skipTest('stdnum/idutils not importable')
            return
        for label, mod, v, v2, z in [('cr.cr',cr,True,True,False),('de.stnr',stnr,True,True,True),('do.cedula',cedula,True,False,True),('li.peid',peid,True,True,False),('pt.cc',cc,True,False,True),('luhn',luhn,True,False,True)]:
            with self.subTest(live='sibling accepts valid', label=label): self.assertIs(mod.is_valid('17291716060'), v)
            with self.subTest(live='sibling second probe', label=label): self.assertIs(mod.is_valid('12345678950'), v2)
            with self.subTest(live='sibling all-zero', label=label): self.assertIs(mod.is_valid('00000000000'), z)
        for label, mod in [('co.nit',nit),('damm',damm),('gs1_128',gs1_128),('no.kontonr',kontonr)]:
            with self.subTest(live='sibling accepts all-zero', label=label): self.assertIs(mod.is_valid('00000000000'), True)
            with self.subTest(live='sibling rejects valid', label=label): self.assertIs(mod.is_valid('17291716060'), False)
        none_valid=['is_ads','is_arrayexpress_array','is_arrayexpress_experiment','is_arxiv','is_arxiv_post_2007','is_arxiv_pre_2007','is_ascl','is_bioproject','is_biosample','is_cstr','is_doi','is_email','is_ensembl','is_genome','is_geo','is_hal','is_handle','is_openalex','is_pmcid','is_raid','is_refseq','is_ror','is_rrid','is_sha1','is_sra','is_uniprot','is_wikidata']
        false_valid=['is_ark','is_ean','is_ean13','is_ean8','is_isbn','is_isbn10','is_isbn13','is_isni','is_issn','is_istc','is_lsid','is_orcid','is_purl','is_rfc3987_ipath_absolute','is_rfc3987_iri','is_swh','is_url','is_urn','is_viaf']
        for name in none_valid:
            with self.subTest(live='idutils none valid', name=name): self.assertIsNone(getattr(idutils,name)('17291716060'))
            with self.subTest(live='idutils none all-zero', name=name): self.assertIsNone(getattr(idutils,name)('00000000000'))
        for name in false_valid:
            with self.subTest(live='idutils false valid', name=name): self.assertIs(getattr(idutils,name)('17291716060'), False)
            with self.subTest(live='idutils false all-zero', name=name): self.assertIs(getattr(idutils,name)('00000000000'), False)
        with self.subTest(live='is_pmid valid'): self.assertEqual(idutils.is_pmid('17291716060').span(), (0, 11))
        with self.subTest(live='is_pmid all-zero'): self.assertEqual(idutils.is_pmid('00000000000').span(), (0, 11))
        with self.subTest(live='is_gnd valid prefix'): self.assertEqual(idutils.is_gnd('17291716060').span(), (0, 9))
        with self.subTest(live='is_gnd second prefix'): self.assertEqual(idutils.is_gnd('12345678950').span(), (0, 10))
        with self.subTest(live='is_gnd all-zero none'): self.assertIsNone(idutils.is_gnd('00000000000'))
        with self.subTest(live='detect valid'): self.assertEqual(idutils.detect_identifier_schemes('17291716060'), ['gnd', 'pmid'])
        with self.subTest(live='detect all-zero'): self.assertEqual(idutils.detect_identifier_schemes('00000000000'), ['pmid'])
        with self.subTest(live='normalize_pid passthrough'): self.assertEqual(idutils.normalize_pid('17291716060', 'tckimlik'), '17291716060')
        with self.subTest(live='to_url empty'): self.assertEqual(idutils.to_url('17291716060', 'tckimlik'), '')
        with self.subTest(live='aadhaar validate'): self.assertEqual(aadhaar.validate('234123412346'), '234123412346')
        with self.subTest(live='aadhaar is_valid'): self.assertIs(aadhaar.is_valid('234567890195'), True)
        with self.subTest(live='aadhaar repeated fails'): self.assertIs(aadhaar.is_valid('222222222222'), False)
        with self.subTest(live='aadhaar all-zero fails'): self.assertIs(aadhaar.is_valid('000000000000'), False)
        with self.subTest(live='uscc validate'): self.assertEqual(uscc.validate('91350100M000100Y43'), '91350100M000100Y43')
        with self.subTest(live='uscc is_valid'): self.assertIs(uscc.is_valid('91350100M000100Y43'), True)
        with self.subTest(live='uscc all-zero passes'): self.assertIs(uscc.is_valid('000000000000000000'), True)
        with self.subTest(live='uscc check digit'): self.assertEqual(uscc.calc_check_digit('91350100M000100Y4'), '3')
        with self.subTest(live='acn validate'): self.assertEqual(acn.validate('004085616'), '004085616')
        with self.subTest(live='acn check digit'): self.assertEqual(acn.calc_check_digit('00408561'), '6')
        with self.subTest(live='acn repeated fails'): self.assertIs(acn.is_valid('111111111'), False)
        with self.subTest(live='abn validate'): self.assertEqual(abn.validate('51824753556'), '51824753556')
        with self.subTest(live='abn check digits'): self.assertEqual(abn.calc_check_digits('824753556'), '51')
        with self.subTest(live='abn bad checksum'): self.assertIs(abn.is_valid('51824753557'), False)
        with self.subTest(live='tfn validate'): self.assertEqual(tfn.validate('123456782'), '123456782')
        with self.subTest(live='tfn spaced validates'): self.assertEqual(tfn.validate('123 456 782'), '123456782')
        with self.subTest(live='tfn all-zero passes'): self.assertEqual(tfn.validate('000000000'), '000000000')
        with self.subTest(live='tfn bad checksum'): self.assertIs(tfn.is_valid('123456783'), False)
        with self.subTest(live='rut validate'): self.assertEqual(rut.validate('76086428-5'), '760864285')
        with self.subTest(live='rut check digit'): self.assertEqual(rut.calc_check_digit('76086428'), '5')
        with self.subTest(live='rut repeated passes'): self.assertIs(rut.is_valid('111111111'), True)
        with self.subTest(live='verhoeff api'): self.assertTrue(all(hasattr(verhoeff, n) for n in ('validate', 'is_valid', 'checksum', 'calc_check_digit')))
        with self.subTest(live='verhoeff valid'): self.assertIs(verhoeff.is_valid('23456789019'), True)
        with self.subTest(live='vkn compact'): self.assertEqual(vkn.compact('4540 5369 20'), '4540 5369 20')
        with self.subTest(live='check_kps exists'): self.assertTrue(hasattr(tk, 'check_kps'))
        with self.subTest(live='check_kps signature'): self.assertEqual(list(inspect.signature(tk.check_kps).parameters), ['number', 'name', 'surname', 'birth_year', 'timeout', 'verify'])
        with self.subTest(live='tckimlik wsdl'): self.assertEqual(tk.tckimlik_wsdl, 'https://tckimlik.nvi.gov.tr/Service/KPSPublic.asmx?WSDL')
    def test_cli(self):
        def invoke(args):
            out=io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                try: code=main(args)
                except SystemExit as exc: code=exc.code
            return code,out.getvalue()
        self.assertEqual(invoke(['--version']), (0,'0.1.0\n'))
        self.assertEqual(invoke([])[0], 1)
        self.assertEqual(invoke(['audit','--fail-on','HIGH'])[0], 1)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp); (p/'README.md').write_text('validate tckimlik')
            code,out=invoke(['audit',tmp,'--json']); self.assertEqual(code,2)
            result=json.loads(out); self.assertEqual(result['findings'][0]['id'],'documented-tckimlik-validation-claim-false')
            self.assertEqual(result['findings'][0]['severity'],'HIGH')
            self.assertEqual(set(result['findings'][0]), {'id','severity','message'})
            self.assertEqual(invoke(['audit',tmp,'--verbose'])[0],2)
            self.assertIn('Documents: 1; Python files: 0', invoke(['audit',tmp,'--verbose'])[1])
            (p/'README.md').write_text('does not validate tckimlik'); (p/'app.py').write_text('from stdnum.tr import tckimlik\ntckimlik.validate(x)')
            code,out=invoke(['audit',tmp,'--json']); self.assertEqual(code,2)
            self.assertEqual(json.loads(out)['findings'][0]['id'],'documented-no-tckimlik-validation-claim-false')
            (p/'README.md').unlink(); (p/'docs').mkdir(); (p/'docs'/'a.md').write_text('validate tckimlik'); (p/'app.py').unlink()
            self.assertEqual(invoke(['audit',tmp])[0],2)
            self.assertEqual(invoke(['audit',tmp,'--ignore','docs/','--ignore','nothing'])[0],0)
            self.assertEqual(invoke(['audit',tmp+'/missing'])[0],1)
            (p/'docs'/'a.md').unlink(); (p/'tests').mkdir(); (p/'tests'/'test_impl.py').write_text('from stdnum.tr import tckimlik\ntckimlik.validate(x)'); (p/'docs'/'a.md').write_text('validate tckimlik')
            self.assertEqual(invoke(['audit',tmp,'--json'])[0],0)
            result=json.loads(invoke(['audit',tmp,'--json'])[1]); self.assertEqual(result['findings'][0]['severity'],'MEDIUM')
            self.assertEqual(invoke(['audit',tmp,'--fail-on','medium'])[0],2)
            (p/'tests'/'test_impl.py').unlink(); (p/'docs'/'a.md').unlink()
            self.assertEqual(invoke(['audit',tmp]), (0,'PASS\n'))
        self.assertEqual(invoke(['audit',str(Path(__file__).resolve().parents[1])])[0],0)

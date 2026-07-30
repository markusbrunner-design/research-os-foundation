#!/usr/bin/env python3
"""Research OS Package Standard 1.0 validator (Foundation 2.0.2 compatible)."""
from __future__ import annotations
import hashlib, json, re, shutil, sys, tempfile, zipfile
from pathlib import Path
from typing import Any

SEMVER=re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
PACKAGE_ID=re.compile(r"^[a-z0-9][a-z0-9._-]*$")
SHA256=re.compile(r"^[0-9a-f]{64}$")
MANIFEST_REQUIRED={"format":str,"format_version":str,"id":str,"name":str,"version":str,"visibility":str,"default_language":str,"description":str}
SOURCE_REQUIRED={"id":str,"title":str,"path":str,"language":str}
RELATION_REQUIRED={"id":str,"subject_id":str,"predicate":str}
ANCHOR_REQUIRED={"id":str,"source_id":str,"kind":str,"start_line":int,"end_line":int}

def load_json(path:Path, errors:list[str])->Any|None:
    try: raw=path.read_text(encoding="utf-8")
    except UnicodeDecodeError: errors.append(f"{path.name}: file is not valid UTF-8"); return None
    except OSError as exc: errors.append(f"{path.name}: cannot be read: {exc}"); return None
    try: return json.loads(raw)
    except json.JSONDecodeError as exc: errors.append(f"{path.name}: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"); return None

def required(obj:dict[str,Any], spec:dict[str,type], label:str, errors:list[str])->None:
    for field,typ in spec.items():
        if field not in obj: errors.append(f"{label}: missing required field '{field}'")
        elif not isinstance(obj[field],typ) or isinstance(obj[field],bool): errors.append(f"{label}: field '{field}' must be {typ.__name__}")
        elif isinstance(obj[field],str) and not obj[field].strip(): errors.append(f"{label}: field '{field}' must not be empty")

def package_root(extracted:Path)->Path:
    if (extracted/'manifest.json').is_file(): return extracted
    dirs=[p for p in extracted.iterdir() if p.is_dir() and p.name!='__MACOSX']
    files=[p for p in extracted.iterdir() if p.is_file() and p.name not in {'.DS_Store'}]
    if len(dirs)==1 and not files and (dirs[0]/'manifest.json').is_file(): return dirs[0]
    return extracted


def validate_optional_data_json(root:Path, errors:list[str])->None:
    """Validate optional JSON knowledge files below data/ without changing legacy packages."""
    data=root/'data'
    if not data.is_dir():
        return
    for path in data.rglob('*.json'):
        try:
            json.loads(path.read_text(encoding='utf-8'))
        except UnicodeDecodeError:
            errors.append(f"{path.relative_to(root)}: file is not valid UTF-8")
        except json.JSONDecodeError as exc:
            errors.append(f"{path.relative_to(root)}: invalid JSON at line {exc.lineno}")


def validate_dir(root:Path)->list[str]:
    errors=[]
    validate_optional_data_json(root, errors)
    if not root.exists(): return [f"Package does not exist: {root}"]
    if not root.is_dir(): return [f"Package path is not a directory: {root}"]
    names=['manifest.json','sources.json','relations.json','citations.json']
    for name in names:
        if not (root/name).is_file(): errors.append(f"Missing required file: {name}")
    if not (root/'data').is_dir(): errors.append("Missing required directory: data")
    if errors: return errors
    manifest=load_json(root/'manifest.json',errors); sources=load_json(root/'sources.json',errors); relations=load_json(root/'relations.json',errors); citations=load_json(root/'citations.json',errors)
    if isinstance(manifest,dict):
        required(manifest,MANIFEST_REQUIRED,'manifest.json',errors)
        if manifest.get('format')!='research-os-package': errors.append("manifest.json: 'format' must be 'research-os-package'")
        if manifest.get('format_version')!='1.0': errors.append("manifest.json: 'format_version' must be '1.0'")
        if isinstance(manifest.get('id'),str) and not PACKAGE_ID.fullmatch(manifest['id']): errors.append("manifest.json: invalid package id")
        if isinstance(manifest.get('version'),str) and not SEMVER.fullmatch(manifest['version']): errors.append("manifest.json: 'version' must use MAJOR.MINOR.PATCH")
        if isinstance(manifest.get('visibility'),str) and manifest['visibility'] not in {'public','private'}: errors.append("manifest.json: 'visibility' must be 'public' or 'private'")
    elif manifest is not None: errors.append('manifest.json: root value must be an object')
    source_ids=set()
    if isinstance(sources,list):
        paths=set(); resolved_root=root.resolve()
        for i,s in enumerate(sources):
            label=f'sources.json[{i}]'
            if not isinstance(s,dict): errors.append(f'{label}: entry must be an object'); continue
            required(s,SOURCE_REQUIRED,label,errors)
            sid=s.get('id')
            if isinstance(sid,str):
                if sid in source_ids: errors.append(f"{label}: duplicate source id '{sid}'")
                source_ids.add(sid)
            pv=s.get('path')
            if not isinstance(pv,str) or not pv: continue
            if pv in paths: errors.append(f"{label}: duplicate source path '{pv}'")
            paths.add(pv); rel=Path(pv)
            if rel.is_absolute(): errors.append(f'{label}: source path must be relative'); continue
            try: target=(root/rel).resolve(); target.relative_to(resolved_root)
            except ValueError: errors.append(f'{label}: source path leaves the package directory'); continue
            if not target.is_file(): errors.append(f'{label}: referenced file does not exist: {pv}'); continue
            try: data=target.read_bytes(); data.decode('utf-8')
            except UnicodeDecodeError: errors.append(f'{label}: referenced text file is not valid UTF-8: {pv}'); continue
            except OSError as exc: errors.append(f'{label}: referenced file cannot be read ({pv}): {exc}'); continue
            h=s.get('sha256')
            if h is not None:
                if not isinstance(h,str) or not SHA256.fullmatch(h): errors.append(f"{label}: 'sha256' must be a lowercase SHA-256 digest")
                elif hashlib.sha256(data).hexdigest()!=h: errors.append(f'{label}: sha256 does not match {pv}')
            bl=s.get('byte_length')
            if bl is not None and (not isinstance(bl,int) or isinstance(bl,bool) or bl<0): errors.append(f"{label}: 'byte_length' must be a non-negative integer")
            elif isinstance(bl,int) and bl!=len(data): errors.append(f'{label}: byte_length does not match {pv}')
    elif sources is not None: errors.append('sources.json: root value must be an array')
    if isinstance(relations,list):
        ids=set()
        for i,r in enumerate(relations):
            label=f'relations.json[{i}]'
            if not isinstance(r,dict): errors.append(f'{label}: entry must be an object'); continue
            required(r,RELATION_REQUIRED,label,errors)
            rid=r.get('id')
            if isinstance(rid,str):
                if rid in ids: errors.append(f"{label}: duplicate relation id '{rid}'")
                ids.add(rid)
            subject=r.get('subject_id')
            if isinstance(subject,str) and subject not in source_ids: errors.append(f"{label}: 'subject_id' references unknown source id '{subject}'")
            if 'object' not in r: errors.append(f"{label}: missing required field 'object'")
            elif r.get('object') is None: errors.append(f"{label}: 'object' must not be null")
            elif isinstance(r.get('object'),dict) and isinstance(r['object'].get('source_id'),str) and r['object']['source_id'] not in source_ids: errors.append(f"{label}: object.source_id references unknown source id '{r['object']['source_id']}'")
            evidence=r.get('evidence')
            if isinstance(evidence,dict) and isinstance(evidence.get('source_id'),str) and evidence['source_id'] not in source_ids: errors.append(f"{label}: evidence.source_id references unknown source id '{evidence['source_id']}'")
    elif relations is not None: errors.append('relations.json: root value must be an array')
    if isinstance(citations,dict):
        anchors=citations.get('anchors')
        if not isinstance(anchors,list): errors.append("citations.json: 'anchors' must be an array")
        else:
            ids=set()
            for i,a in enumerate(anchors):
                label=f'citations.json.anchors[{i}]'
                if not isinstance(a,dict): errors.append(f'{label}: entry must be an object'); continue
                required(a,ANCHOR_REQUIRED,label,errors)
                aid=a.get('id')
                if isinstance(aid,str):
                    if aid in ids: errors.append(f"{label}: duplicate anchor id '{aid}'")
                    ids.add(aid)
                if isinstance(a.get('source_id'),str) and a['source_id'] not in source_ids: errors.append(f"{label}: unknown source id '{a['source_id']}'")
                start,end=a.get('start_line'),a.get('end_line')
                if isinstance(start,int) and not isinstance(start,bool) and start<1: errors.append(f"{label}: 'start_line' must be positive")
                if isinstance(end,int) and not isinstance(end,bool) and end<1: errors.append(f"{label}: 'end_line' must be positive")
                if isinstance(start,int) and isinstance(end,int) and end<start: errors.append(f"{label}: 'end_line' must not be smaller than 'start_line'")
                h=a.get('text_sha256')
                if h is not None and (not isinstance(h,str) or not SHA256.fullmatch(h)): errors.append(f"{label}: 'text_sha256' must be a lowercase SHA-256 digest")
    elif citations is not None: errors.append('citations.json: root value must be an object')
    return errors

def validate(path:Path)->list[str]:
    if path.is_dir(): return validate_dir(path)
    if not path.exists(): return [f'Package does not exist: {path}']
    if path.suffix.lower() not in {'.zip','.rpk'}: return [f'Unsupported package type: {path.suffix or "none"}']
    try:
        with tempfile.TemporaryDirectory(prefix='research-os-validate-') as tmp:
            with zipfile.ZipFile(path) as z:
                for info in z.infolist():
                    target=(Path(tmp)/info.filename).resolve()
                    try: target.relative_to(Path(tmp).resolve())
                    except ValueError: return ['Archive contains an unsafe path']
                z.extractall(tmp)
            return validate_dir(package_root(Path(tmp)))
    except zipfile.BadZipFile: return ['Package archive is not a valid ZIP/RPK file']

def main(argv:list[str])->int:
    if len(argv)!=2: print('Usage: python3 validator/validator.py <package-directory-or-archive>'); return 2
    path=Path(argv[1]); errors=validate(path)
    if errors:
        print(f'INVALID: {path}')
        for e in errors: print(f'- {e}')
        return 1
    print(f'VALID: {path}'); return 0
if __name__=='__main__': raise SystemExit(main(sys.argv))

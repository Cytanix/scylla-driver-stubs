"""Compare the pinned wheel's module inventory and public definitions with the stubs."""

import ast
import importlib
from importlib.metadata import distribution
from importlib.machinery import EXTENSION_SUFFIXES
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def inventory(root):
    return {
        module_name(path.relative_to(root).as_posix(), ".pyi"): path
        for path in root.rglob("*.pyi")
    }


def module_name(path, suffix):
    return path.removesuffix(suffix).removesuffix("/__init__").replace("/", ".")


def definitions(path):
    """Collect direct public definitions and callable shapes, including class members."""
    def walk(nodes, prefix=""):
        result = {}
        for node in nodes:
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                if node.name.startswith("_") and node.name != "__init__":
                    continue
                name = prefix + node.name
                if isinstance(node, ast.ClassDef):
                    result[name] = None
                    result.update(walk(node.body, name + "."))
                else:
                    args = node.args
                    result[name] = (
                        tuple(arg.arg for arg in args.posonlyargs),
                        tuple(arg.arg for arg in args.args),
                        tuple(arg.arg for arg in args.kwonlyargs),
                        len(args.defaults),
                        tuple(default is not None for default in args.kw_defaults),
                        args.vararg is not None,
                        args.kwarg is not None,
                    )
            elif isinstance(node, (ast.Assign, ast.AnnAssign)):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                for target in targets:
                    if isinstance(target, ast.Name) and not target.id.startswith("_"):
                        result[target.id if not prefix else prefix + target.id] = None
        return result

    return walk(ast.parse(path.read_text()).body)


def main():
    driver = distribution("scylla-driver")
    if driver.version != "3.29.13":
        raise SystemExit(f"Expected scylla-driver 3.29.13, found {driver.version}")
    source = {}
    native = set()
    for entry in driver.files or ():
        path = entry.as_posix()
        if not path.startswith("cassandra/"):
            continue
        if path.endswith(".py"):
            source[module_name(path, ".py")] = entry.locate()
        for suffix in EXTENSION_SUFFIXES:
            if path.endswith(suffix):
                native.add(module_name(path, suffix))
                break

    generated = inventory(ROOT / "generated")
    shipped = inventory(ROOT / "src")
    shipped = {name.replace("cassandra-stubs", "cassandra", 1): path for name, path in shipped.items()}
    modules = source.keys() | native
    print(f"# Module inventory for scylla-driver {driver.version}\n")
    print(f"{len(modules)} installed modules, {len(generated)} generated stubs, "
          f"{len(shipped)} shipping stubs. {len(native)} modules have native extensions.\n")
    print("| Module | Runtime | Generated | Shipping | Import | Missing runtime names (generated / shipping) | Missing source definitions (generated / shipping) | Source signature differences (generated / shipping) |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- |")
    gaps = []
    for name in sorted(modules | generated.keys() | shipped.keys()):
        kind = "Python + native" if name in native and name in source else (
            "Native" if name in native else "Python" if name in source else "Absent"
        )
        try:
            runtime = importlib.import_module(name)
        except Exception as error:
            status = type(error).__name__
            runtime_names = set()
        else:
            status = "OK"
            runtime_names = {
                key for key, value in vars(runtime).items()
                if not key.startswith("_") and getattr(value, "__module__", None) == name
            }

        source_defs = definitions(source[name]) if name in source else {}
        counts = []
        for collection in (generated, shipped):
            stub_defs = definitions(collection[name]) if name in collection else {}
            missing_runtime = sorted(runtime_names - stub_defs.keys())
            missing_source = sorted(source_defs.keys() - stub_defs.keys())
            signatures = sorted(
                key for key in source_defs.keys() & stub_defs.keys()
                if source_defs[key] is not None and source_defs[key] != stub_defs[key]
            )
            counts.append(tuple(map(len, (missing_runtime, missing_source, signatures))))
            if missing_runtime or missing_source or signatures:
                label = "generated" if collection is generated else "shipping"
                gaps.append((name, label, missing_runtime, missing_source, signatures))
        summary = " | ".join(f"{left} / {right}" for left, right in zip(*counts))
        print(f"| `{name}` | {kind} | {'Yes' if name in generated else '—'} | "
              f"{'Yes' if name in shipped else '—'} | {status} | {summary} |")
    print("\n## Definition and signature differences\n")
    for name, label, runtime, missing, signatures in gaps:
        details = " · ".join(
            f"{title} " + ", ".join(f"`{item}`" for item in items)
            for title, items in (
                ("Runtime names", runtime), ("Source definitions", missing), ("Signature shapes", signatures)
            ) if items
        )
        print(f"- `{name}` ({label}). {details}")


if __name__ == "__main__":
    main()

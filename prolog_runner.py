import subprocess
import tempfile

def run_query(query):
    query = query.strip()
    if query.endswith('.'):
        query = query[:-1]

    prolog_code = f"""
:- consult('students_KB.pl').

run :-
    {query},
    term_variables(({query}), Vars),
    print_named_bindings(Vars),
    fail.
run.

% Only print variables with real names (not anonymous like _1234)
print_named_bindings([]).
print_named_bindings([Var|Rest]) :-
    term_string(Var, Name),
    atom_string(Var, ValueString),
    (   sub_atom(Name, 0, 1, _, FirstChar),
        char_type(FirstChar, upper)
    ->  write(Name), write('='), write(Var), nl
    ;   true
    ),
    print_named_bindings(Rest).

:- run, halt.
"""

    with tempfile.NamedTemporaryFile(suffix=".pl", delete=False, mode='w') as f:
        f.write(prolog_code)
        fname = f.name

    result = subprocess.run(
        ["swipl", "-q", "-f", fname],
        capture_output=True,
        text=True,
        timeout=5
    )

    if result.stderr:
        return {"error": result.stderr.strip()}

    lines = result.stdout.strip().split("\n")
    results = []

    for line in lines:
        if "=" in line:
            var, val = line.split("=")
            results.append({var.strip(): val.strip()})

    return {"results": results}

#!/usr/bin/env python3
"""Builds the local test driver. It is installed only in the test instance and is never part of the pack."""
import os, shutil, subprocess, sys, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "core"), str(HERE.parent / "tools")]
sys.dont_write_bytecode = True
import build as core, pack

cp = core.classpath() + [str(j) for j in (pack.SOURCE / "mods").glob("ftb-*.jar")] + [str(j) for j in sorted((core.PRISM / "libraries/org/lwjgl").glob("lwjgl-glfw/3.3.3/lwjgl-glfw-3.3.3.jar"))]
out = HERE / "build"
shutil.rmtree(out, ignore_errors=True)
(out / "classes").mkdir(parents=True)
(out / "args").write_text('-cp "' + os.pathsep.join(cp) + '"\n"' + str(HERE / "src/lstest/Driver.java") + '"')
subprocess.run([str(core.JDK / "bin/javac"), "--release", "21", "-encoding", "UTF-8", "-proc:none",
                "-d", str(out / "classes"), "@" + str(out / "args")], check=True)
shutil.copytree(HERE / "src/META-INF", out / "classes/META-INF")
jar = out / "lstestdriver.jar"
with zipfile.ZipFile(jar, "w") as z:
    for p in sorted((out / "classes").rglob("*")):
        if p.is_file():
            z.write(p, p.relative_to(out / "classes").as_posix())
print(jar)

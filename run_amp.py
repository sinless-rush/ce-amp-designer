import re, shutil, subprocess, pathlib
import numpy as np

def run_spice(netlist, folder="work"):
	d = pathlib.Path(folder)
	d.mkdir(exist_ok=True)
	(d / "amp.cir").write_text(netlist)

	exe = "ngspice_con" if shutil.which("ngspice_con") else "ngspice"

	r = subprocess.run([exe, "-b", "amp.cir"], cwd=d, capture_output=True, text=True)


	volts = {m.group(1): float(m.group(2)) for m in re.finditer(r"^(\S+)\s*=\s*([-\d.eE+]+)", r.stdout, re.M)}
	if not volts:
		print(r.stdout[-2000:], r.stderr[-2000:])
		raise SystemExit("ngspice produced no voltage - see output above")

	ac = np.loadtxt(d / "ac.dat")
	return volts, ac[:,0], ac[:,1]

if __name__ == "__main__":
	volts, freq, mag = run_spice((pathlib.Path("work") / "amp.cir").read_text())
	print(volts)
	print("gain at 10 kHz:", mag[np.argmin(abs(freq - 10_000))])
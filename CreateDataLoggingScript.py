# CreateDataLoggingScript.py
# Generates a Vensim DSS command script (GeneratedDataLoggingScript.cmd) for batch runs.
#   - Run 1: BAU (no policy)                   -> NoSettings.tsv
#   - Run 2: 2035 NDC 61% reduction scenario   -> 2035NDC_61pct_reduction.tsv
#   - Variables to export = OutputVarsToExport.lst (one variable per line)
# Usage (from the model folder). Vensim DSS 11.1 cannot find the command script if the folder
# path contains non-ASCII characters, so keep the model folder on an ASCII-only path (e.g. C:\EPS\...).
#   python CreateDataLoggingScript.py
#   "C:\Program Files\Vensim\vendss64.exe" GeneratedDataLoggingScript.cmd
# Based on Energy Innovation's EPS CreateDataLoggingScript.py (GPLv3). Modified by NEXTgroup.

ModelFile = "EPS.mdl"
FirstYear = "2021"
FinalYear = "2050"
OutputScript = "GeneratedDataLoggingScript.cmd"
VarsFile = "OutputVarsToExport.lst"

# "" = BAU. Add cin file names to run more scenarios.
SettingsFiles = ["",
                 "2035NDC_61pct_reduction.cin"]


def write_empty_tsv(fname, runname):
    # Create an empty output file first (avoids Vensim VDF2TAB appending to an existing file)
    with open(fname, 'w', encoding='utf-8') as tsv:
        years = [str(y) for y in range(int(FirstYear), int(FinalYear) + 1)]
        tsv.write("Time\t" + runname + "\t" + "\t".join(years) + "\n")


with open(OutputScript, 'w', encoding='utf-8') as f:
    f.write('SPECIAL>LOADMODEL|"' + ModelFile + '"\n\n')
    f.write("SIMULATE>SAVELIST|" + VarsFile + "\n")

    for SettingsFile in SettingsFiles:
        RunName = "NoSettings" if len(SettingsFile) < 5 else SettingsFile[:-4]
        Tsv = RunName + ".tsv"
        write_empty_tsv(Tsv, RunName)

        f.write("SIMULATE>RUNNAME|" + RunName + "\n")
        f.write("SIMULATE>READCIN|" + SettingsFile + "\n")
        f.write("MENU>RUN|O\n")
        f.write("MENU>VDF2TAB|" + RunName + ".vdfx|" + Tsv + "|" + VarsFile + "|+!||"
                + FirstYear + "|" + FinalYear + "|:" + RunName + "\n")
        f.write("FILE>DELETE|" + RunName + ".vdfx\n\n")

    f.write("SIMULATE>SAVELIST|\n")
    f.write("MENU>EXIT\n")

print("Generated " + OutputScript + " for " + str(len(SettingsFiles)) + " runs")

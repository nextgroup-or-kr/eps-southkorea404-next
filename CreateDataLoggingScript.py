# CreateDataLoggingScript.py
# Vensim DSS 배치 실행용 명령 스크립트(GeneratedDataLoggingScript.cmd)를 만든다.
#   - 런 1: BAU (정책 없음)            -> NoSettings.tsv
#   - 런 2: 2035 NDC 61% 감축 시나리오  -> 61%감축 시나리오.tsv
#   - 내보낼 변수 = OutputVarsToExport.lst (한 줄에 변수 하나)
# 사용법 (모델 폴더에서). Vensim DSS 11.1 은 경로에 한글 등 비영문 문자가 있으면
# 명령 스크립트를 찾지 못하므로, 모델 폴더는 영문 경로(예: C:\EPS\...)에 둔다.
#   python CreateDataLoggingScript.py
#   "C:\Program Files\Vensim\vendss64.exe" GeneratedDataLoggingScript.cmd
# 원본: Energy Innovation EPS 의 CreateDataLoggingScript.py (GPLv3). NEXTgroup 수정.

ModelFile = "EPS.mdl"
FirstYear = "2021"
FinalYear = "2050"
OutputScript = "GeneratedDataLoggingScript.cmd"
VarsFile = "OutputVarsToExport.lst"

# "" = BAU. 시나리오를 더 돌리려면 cin 파일 이름을 추가한다.
SettingsFiles = ["",
                 "61%감축 시나리오.cin"]


def write_empty_tsv(fname, runname):
    # 빈 결과 파일을 먼저 만든다 (Vensim VDF2TAB 이 기존 파일에 덧붙이는 문제 회피)
    with open(fname, 'w', encoding='utf-8') as tsv:
        years = [str(y) for y in range(int(FirstYear), int(FinalYear) + 1)]
        tsv.write("Time\t" + runname + "\t" + "\t".join(years) + "\n")


with open(OutputScript, 'w', encoding='utf-8') as f:  # 파일 이름의 한글 때문에 UTF-8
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
